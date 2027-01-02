(function () {
  "use strict";

  const EVENT_PREFIX = "arapca-comic-pilot-v1:event:";
  const STORY_SLUG = "keremin-iyilik-gunu";
  const MEDIA_BASE = "media/cizgi-hikayeler/" + STORY_SLUG + "/";
  const ALLOWED_IDS = Object.freeze([
    "p18-305", "p18-306", "p18-307", "p18-308",
    "p18-309", "p18-310", "p18-311", "p18-312",
    "p18-313", "p18-314", "p18-315", "p18-316"
  ]);
  const MODES = Object.freeze({ RECALL: "recall", LISTEN: "listen", NO_IMAGE: "no_image" });

  function isExpectedMedia(path, id, kind) {
    if (typeof path !== "string") return false;
    const expected = MEDIA_BASE + kind + "/" + id + (kind === "image" ? ".jpg" : ".mp3");
    return path.trim() === expected;
  }

  function readItemsFromDom(doc) {
    const cards = Array.from(doc.querySelectorAll(".story .story-card[data-source-id]"));
    const byId = new Map();
    cards.forEach((card) => {
      const id = (card.getAttribute("data-source-id") || "").trim();
      if (!ALLOWED_IDS.includes(id) || byId.has(id)) return;
      const arEl = card.querySelector(".arabic-audio span[lang=ar], .arabic-audio span[lang='ar']");
      const trEl = card.querySelector(".tr");
      const artEl = card.querySelector("img.art");
      const audBtn = card.querySelector(".arabic-audio");
      const rawArt = artEl ? (artEl.getAttribute("src") || "") : "";
      const rawAud = audBtn ? (audBtn.getAttribute("data-audio") || "") : "";
      byId.set(id, {
        wordId: id,
        arabicText: arEl ? (arEl.textContent || "").trim() : "",
        turkishMeaning: trEl ? (trEl.textContent || "").trim() : "",
        imageSrc: isExpectedMedia(rawArt, id, "image") ? rawArt.trim() : "",
        audioSrc: isExpectedMedia(rawAud, id, "audio") ? rawAud.trim() : ""
      });
    });
    return ALLOWED_IDS.map((id) => byId.get(id)).filter(Boolean);
  }

  function makeSession(mode, seq) {
    return {
      sessionId: "s-" + seq + "-" + (globalThis.crypto?.randomUUID?.() || Date.now().toString(36) + "-" + Math.random().toString(36).slice(2)),
      mode,
      firstAnswer: "",
      firstAnswerLocked: false,
      dontKnow: false,
      hintUsed: false,
      revealed: false,
      selfEvalSaved: false,
      skipped: false,
      recorded: Object.freeze({ first: false, hint: false, reveal: false, eval: false })
    };
  }

  function canRequestHint(session) {
    return session.mode === MODES.RECALL && !session.hintUsed && !session.revealed && (session.firstAnswerLocked || session.dontKnow);
  }

  function canRevealAnswer(session) {
    return Boolean(session.firstAnswerLocked || session.dontKnow);
  }

  function canAdvanceNext(session) {
    if (session.skipped) return true;
    if (!session.revealed) return false;
    return session.mode === MODES.LISTEN ? true : Boolean(session.selfEvalSaved);
  }

  function buildMediaPlan(item, session) {
    if (session.mode === MODES.NO_IMAGE) {
      return { showHintImg: false, showAnswerImg: false, imgSrc: "", imgAlt: "", canAudio: false, audioSrc: "" };
    }
    if (session.mode === MODES.LISTEN) {
      const showAnsImg = Boolean(session.revealed && item.imageSrc);
      return {
        showHintImg: false,
        showAnswerImg: showAnsImg,
        imgSrc: showAnsImg ? item.imageSrc : "",
        imgAlt: showAnsImg ? item.turkishMeaning : "",
        canAudio: Boolean(item.audioSrc),
        audioSrc: item.audioSrc
      };
    }
    const showHintImg = Boolean(session.hintUsed && !session.revealed && item.imageSrc);
    const showAnswerImg = Boolean(session.revealed && item.imageSrc);
    return {
      showHintImg,
      showAnswerImg,
      imgSrc: showHintImg || showAnswerImg ? item.imageSrc : "",
      imgAlt: showHintImg ? "Görsel ipucu" : showAnswerImg ? item.turkishMeaning : "",
      canAudio: Boolean(session.revealed && item.audioSrc),
      audioSrc: session.revealed ? item.audioSrc : ""
    };
  }

  function emitEvent(storage, sessionId, wordId, eventType, extra) {
    if (!storage || typeof storage.setItem !== "function") return false;
    try {
      const key = EVENT_PREFIX + sessionId + ":" + eventType + ":" + Date.now() + ":" + Math.random().toString(36).slice(2, 7);
      const body = Object.assign({ schema: "arapca-comic-pilot-v1", sessionId, wordId, event: eventType, ts: Date.now() }, extra || {});
      storage.setItem(key, JSON.stringify(body));
      return true;
    } catch (_) { return false; }
  }

  function stopAudioEl(el) {
    if (!el) return;
    try {
      if (typeof el.pause === "function") el.pause();
      if ("currentTime" in el) el.currentTime = 0;
    } catch (_) {}
  }

  function initPilot(doc, storage) {
    const trigger = doc.getElementById("kerem-calis-btn");
    const storyEl = doc.querySelector("section.story");
    if (!trigger || !storyEl) return;

    const items = readItemsFromDom(doc);
    const comicAudio = doc.getElementById("comic-audio");
    const pilotAudio = typeof Audio === "function" ? new Audio() : null;
    if (pilotAudio) pilotAudio.preload = "none";

    let open = false, idx = 0, seq = 1, completedAll = false, skipped = 0, errMsg = "", statusMsg = "", storageFailed = false;
    let session = makeSession(MODES.RECALL, seq++);

    const panel = doc.createElement("section");
    panel.id = "kerem-calis-panel";
    panel.className = "pilot-panel";
    panel.setAttribute("aria-label", "Kerem'in İyilik Günü Çalış Kartı");
    panel.hidden = true;
    panel.inert = true;
    storyEl.insertAdjacentElement("beforebegin", panel);

    function stopAllAudio() {
      stopAudioEl(pilotAudio);
      stopAudioEl(comicAudio);
      for (const b of storyEl.querySelectorAll(".arabic-audio[aria-pressed=true]")) { b.setAttribute("aria-pressed", "false"); const s=b.querySelector(".speaker"); if(s) s.textContent="▶"; }
    }

    function setStoryHidden(flag) {
      storyEl.hidden = flag;
      storyEl.inert = flag;
      trigger.setAttribute("aria-expanded", String(flag));
    }

    function recordOnce(flagName, eventType, data) {
      if (session.recorded[flagName]) return false;
      session.recorded = Object.freeze(Object.assign({}, session.recorded, { [flagName]: true }));
      if (!emitEvent(storage, session.sessionId, items[idx].wordId, eventType, data)) storageFailed = true;
      return true;
    }

    function playAudio(src) {
      if (!src || !pilotAudio) return;
      stopAudioEl(comicAudio);
      stopAudioEl(pilotAudio);
      pilotAudio.src = src;
      const playingSession=session.sessionId;
      const res = typeof pilotAudio.play === "function" ? pilotAudio.play() : null;
      if (res && typeof res.catch === "function") {
        res.catch(() => {
          if (!open || session.sessionId!==playingSession) return;
          errMsg = "Ses oynatılamadı; bağlantıyı veya tarayıcı ses iznini kontrol edin.";
          render();
        });
      }
    }

    function openPanel() {
      if (items.length !== 12 || items.some(x=>!x.arabicText||!x.turkishMeaning||!x.imageSrc||!x.audioSrc)) {
        trigger.textContent = "Çalış (12 panel doğrulanamadı)";
        return;
      }
      stopAllAudio();
      open = true;
      completedAll = false;
      skipped = 0;
      errMsg = "";
      statusMsg = "";
      idx = 0;
      session = makeSession(session.mode, seq++);
      setStoryHidden(true);
      panel.hidden = false;
      panel.inert = false;
      render("[data-mode-btn]");
    }

    function closePanel() {
      stopAllAudio();
      open = false;
      panel.hidden = true;
      panel.inert = true;
      setStoryHidden(false);
      if (typeof trigger.focus === "function") trigger.focus();
    }

    function render(focusSelector) {
      if (!open) return;
      panel.textContent = "";

      const top = doc.createElement("div");
      top.className = "pilot-header";
      const h2 = doc.createElement("h2");
      h2.className = "pilot-title";
      h2.textContent = "Çalış Kartı";
      const closeBtn = doc.createElement("button");
      closeBtn.type = "button";
      closeBtn.className = "pilot-btn";
      closeBtn.setAttribute("aria-label", "Çalış kartını kapat");
      closeBtn.textContent = "Kapat";
      closeBtn.addEventListener("click", closePanel);
      top.append(h2, closeBtn);
      panel.appendChild(top);

      if (completedAll) {
        const doneBox = doc.createElement("div");
        doneBox.className = "pilot-card";
        const p = doc.createElement("p");
        p.textContent = skipped ? "Oturum tamamlandı. Atlanan: " + skipped + " / 12." : "12 kart tamamlandı.";
        const restartBtn = doc.createElement("button");
        restartBtn.type = "button";
        restartBtn.className = "pilot-btn pilot-btn--primary";
        restartBtn.textContent = "Baştan başlat";
        restartBtn.addEventListener("click", () => {
          completedAll = false;
          skipped = 0;
          idx = 0;
          session = makeSession(session.mode, seq++);
          errMsg = "";
          statusMsg = "";
          render("[data-mode-btn]");
        });
        doneBox.append(p, restartBtn);
        panel.appendChild(doneBox);
        restartBtn.focus();
        return;
      }

      const item = items[idx];
      const media = buildMediaPlan(item, session);

      const modeGroup = doc.createElement("div");
      modeGroup.className = "pilot-modes";
      modeGroup.setAttribute("role", "group");
      modeGroup.setAttribute("aria-label", "Çalışma modu");
      [
        { id: MODES.RECALL, label: "Hatırla ve aç" },
        { id: MODES.LISTEN, label: "Dinle ve anla" },
        { id: MODES.NO_IMAGE, label: "Resimsiz anlam yoklaması" }
      ].forEach((m) => {
        const b = doc.createElement("button");
        b.type = "button";
        b.className = "pilot-mode-btn";
        b.setAttribute("data-mode-btn", m.id);
        b.setAttribute("aria-pressed", String(session.mode === m.id));
        b.textContent = m.label;
        b.addEventListener("click", () => {
          if (session.mode===m.id) return;
          idx=0; skipped=0;
          stopAllAudio();
          errMsg = "";
          statusMsg = "";
          session = makeSession(m.id, seq++);
          render(`[data-mode-btn="${m.id}"]`);
        });
        modeGroup.appendChild(b);
      });
      panel.appendChild(modeGroup);

      const card = doc.createElement("div");
      card.className = "pilot-card";

      if (session.mode === MODES.LISTEN) {
        const note = doc.createElement("p");
        note.className = "pilot-note";
        note.textContent = "Deneysel dinleme (onaysız, puanlanmaz)";
        const audBtn = doc.createElement("button");
        audBtn.type = "button";
        audBtn.className = "pilot-btn pilot-btn--primary";
        audBtn.setAttribute("data-audio-btn", "1");
        audBtn.textContent = "Sesi dinle";
        audBtn.addEventListener("click", () => {
          playAudio(media.audioSrc);
          emitEvent(storage, session.sessionId, item.wordId, "listen_play", { mode: MODES.LISTEN, scored: false });
        });
        card.append(note, audBtn);
      } else {
        const ar = doc.createElement("p");
        ar.className = "pilot-ar";
        ar.setAttribute("lang", "ar");
        ar.setAttribute("dir", "rtl");
        ar.textContent = item.arabicText;
        card.appendChild(ar);
      }

      const lbl = doc.createElement("label");
      lbl.className = "pilot-label";
      lbl.setAttribute("for", "pilot-ans-input");
      lbl.textContent = "Türkçe yanıt";
      const inp = doc.createElement("input");
      inp.id = "pilot-ans-input";
      inp.className = "pilot-input";
      inp.type = "text";
      inp.disabled = session.firstAnswerLocked || session.dontKnow;
      inp.value = session.firstAnswer;
      inp.addEventListener("input", () => { session.firstAnswer = inp.value; });
      card.append(lbl, inp);

      const act = doc.createElement("div");
      act.className = "pilot-actions";

      const saveBtn = doc.createElement("button");
      saveBtn.type = "button";
      saveBtn.className = "pilot-btn pilot-btn--primary";
      saveBtn.disabled = session.firstAnswerLocked || session.dontKnow;
      saveBtn.textContent = "İlk yanıtı kaydet";
      saveBtn.addEventListener("click", () => {
        const v = inp.value.trim();
        if (!v) {
          errMsg = "Önce Türkçe yanıt yazın veya Bilmiyorum seçin.";
          render("#pilot-ans-input");
          return;
        }
        session.firstAnswer = v;
        session.firstAnswerLocked = true;
        errMsg = "";
        statusMsg = "İlk yanıt kaydedildi.";
        recordOnce("first", "first_answer", { mode: session.mode, answer: v });
        render("[data-reveal-btn]");
      });
      act.appendChild(saveBtn);

      const dkBtn = doc.createElement("button");
      dkBtn.type = "button";
      dkBtn.className = "pilot-btn";
      dkBtn.disabled = session.firstAnswerLocked || session.dontKnow;
      dkBtn.textContent = "Bilmiyorum";
      dkBtn.addEventListener("click", () => {
        session.dontKnow = true;
        session.firstAnswer = "";
        errMsg = "";
        statusMsg = "Bilmiyorum kaydedildi.";
        recordOnce("first", "dont_know", { mode: session.mode });
        render("[data-reveal-btn]");
      });
      act.appendChild(dkBtn);

      if (session.mode === MODES.RECALL) {
        const hintBtn = doc.createElement("button");
        hintBtn.type = "button";
        hintBtn.className = "pilot-btn";
        hintBtn.setAttribute("data-hint-btn", "1");
        hintBtn.disabled = !canRequestHint(session);
        hintBtn.textContent = "Görsel ipucu";
        hintBtn.addEventListener("click", () => {
          if (!canRequestHint(session)) return;
          session.hintUsed = true;
          errMsg = "";
          recordOnce("hint", "hint_used", { mode: session.mode });
          render("[data-reveal-btn]");
        });
        act.appendChild(hintBtn);
      }

      const revBtn = doc.createElement("button");
      revBtn.type = "button";
      revBtn.className = "pilot-btn";
      revBtn.setAttribute("data-reveal-btn", "1");
      revBtn.disabled = !canRevealAnswer(session) || session.revealed;
      revBtn.textContent = "Cevabı aç";
      revBtn.addEventListener("click", () => {
        if (session.revealed) return;
        if (!canRevealAnswer(session)) {
          errMsg = "Önce ilk yanıtı kaydedin veya Bilmiyorum seçin.";
          render("#pilot-ans-input");
          return;
        }
        session.revealed = true;
        errMsg = "";
        recordOnce("reveal", "answer_revealed", { mode: session.mode });
        render("[data-revealed-answer]");
      });
      act.appendChild(revBtn);

      const skipBtn = doc.createElement("button");
      skipBtn.type = "button";
      skipBtn.className = "pilot-btn";
      skipBtn.textContent = "Atla";
      skipBtn.disabled = canAdvanceNext(session);
      skipBtn.addEventListener("click", () => {
        stopAllAudio();
        session.skipped = true;
        skipped++;
        emitEvent(storage, session.sessionId, item.wordId, "card_skipped", { mode: session.mode });
        if (idx + 1 >= items.length) {
          completedAll = true;
          render();
          return;
        }
        idx += 1;
        session = makeSession(session.mode, seq++);
        errMsg = "";
        statusMsg = "";
        render("[data-mode-btn]");
      });
      act.appendChild(skipBtn);

      const nextBtn = doc.createElement("button");
      nextBtn.type = "button";
      nextBtn.className = "pilot-btn";
      nextBtn.disabled = !canAdvanceNext(session);
      nextBtn.setAttribute("data-next-btn","1");
      nextBtn.textContent = "Sonraki kart";
      nextBtn.addEventListener("click", () => {
        if (!canAdvanceNext(session)) return;
        stopAllAudio();
        if (idx + 1 >= items.length) {
          completedAll = true;
          render();
          return;
        }
        idx += 1;
        session = makeSession(session.mode, seq++);
        errMsg = "";
        statusMsg = "";
        render("[data-mode-btn]");
      });
      act.appendChild(nextBtn);
      card.appendChild(act);

      if (media.showHintImg && media.imgSrc) {
        const hintImg = doc.createElement("img");
        hintImg.className = "pilot-art";
        hintImg.src = media.imgSrc;
        hintImg.alt = media.imgAlt;
        hintImg.setAttribute("aria-label", media.imgAlt);
        card.appendChild(hintImg);
      }

      if (session.revealed) {
        const box = doc.createElement("div");
        box.className = "pilot-answer";
        const trP = doc.createElement("p");
        trP.textContent = item.turkishMeaning;
        trP.setAttribute("data-revealed-answer", "1"); trP.tabIndex=-1;
        box.appendChild(trP);

        if (session.mode === MODES.LISTEN && item.arabicText) {
          const arRev = doc.createElement("p");
          arRev.className = "pilot-ar";
          arRev.setAttribute("lang", "ar");
          arRev.setAttribute("dir", "rtl");
          arRev.textContent = item.arabicText;
          box.appendChild(arRev);
        }

        if (media.showAnswerImg && media.imgSrc) {
          const ansImg = doc.createElement("img");
          ansImg.className = "pilot-art";
          ansImg.src = media.imgSrc;
          ansImg.alt = media.imgAlt;
          box.appendChild(ansImg);
        }

        if (session.mode === MODES.RECALL && media.canAudio) {
          const playBtn = doc.createElement("button");
          playBtn.type = "button";
          playBtn.className = "pilot-btn";
          playBtn.textContent = "Sesi dinle";
          playBtn.addEventListener("click", () => {
            playAudio(media.audioSrc);
            emitEvent(storage, session.sessionId, item.wordId, "recall_audio_play", { mode: MODES.RECALL, scored: false });
          });
          const aNote = doc.createElement("p");
          aNote.className = "pilot-note";
          aNote.textContent = "Ses onaysızdır ve puanlanmaz.";
          box.append(playBtn, aNote);
        }

        if (session.mode !== MODES.LISTEN && !session.selfEvalSaved) {
          const evRow = doc.createElement("div");
          evRow.className = "pilot-eval";
          [
            { label: "Hatırladım", ok: true },
            { label: "Tekrar", ok: false }
          ].forEach((opt) => {
            const eb = doc.createElement("button");
            eb.type = "button";
            eb.className = "pilot-btn";
            eb.textContent = opt.label;
            eb.addEventListener("click", () => {
              session.selfEvalSaved = true;
              statusMsg = "Öz değerlendirme kaydedildi.";
              recordOnce("eval", "self_evaluation", { mode: session.mode, remembered: opt.ok, hintUsed: session.hintUsed, dontKnow: session.dontKnow });
              render("[data-next-btn]");
            });
            evRow.appendChild(eb);
          });
          box.appendChild(evRow);
        }

        card.appendChild(box);
      }

      if (errMsg) {
        const ep = doc.createElement("p");
        ep.className = "pilot-error";
        ep.setAttribute("role", "alert");
        ep.textContent = errMsg;
        card.appendChild(ep);
      } else if (statusMsg) {
        const sp = doc.createElement("p");
        sp.className = "pilot-note";
        sp.setAttribute("role", "status");
        sp.textContent = statusMsg;
        card.appendChild(sp);
      }

      if (storageFailed) { const warning=doc.createElement("p"); warning.className="pilot-error"; warning.setAttribute("role","alert"); warning.textContent="İlerleme bu cihazda kaydedilemedi; bu oturumda çalışabilirsin."; card.appendChild(warning); }
      panel.appendChild(card);

      const foot = doc.createElement("footer");
      foot.className = "pilot-footer";
      const cSpan = doc.createElement("span");
      cSpan.textContent = (idx + 1) + " / " + items.length;
      const pSpan = doc.createElement("span");
      pSpan.textContent = "Pilot · ana tekrar geçmişi ayrı";
      foot.append(cSpan, pSpan);
      panel.appendChild(foot);

      if (focusSelector) {
        const target = panel.querySelector(focusSelector);
        if (target && !target.disabled && typeof target.focus === "function") target.focus();
      }
    }

    trigger.addEventListener("click", () => (open ? closePanel() : openPanel()));
    if (typeof window !== "undefined" && typeof window.addEventListener === "function") {
      window.addEventListener("pagehide", stopAllAudio);
    }
    if (typeof doc.addEventListener === "function") {
      doc.addEventListener("visibilitychange", () => {
        if (doc.hidden) stopAllAudio();
      });
    }
  }

  if (typeof document !== "undefined") {
    const boot=()=>{let storage=null;try{storage=globalThis.localStorage}catch{}initPilot(document,storage)};
    if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = {
      EVENT_PREFIX,
      ALLOWED_IDS,
      MODES,
      readItemsFromDom,
      makeSession,
      canRequestHint,
      canRevealAnswer,
      canAdvanceNext,
      buildMediaPlan,
      emitEvent,
      initPilot
    };
  }
})();
