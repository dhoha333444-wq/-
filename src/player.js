(() => {
  'use strict';
  const checkpointQuestions = [
    {
      id: 'concept',
      question: 'أي عبارة تصف مفهوم التصميم التعليمي كما عرضه الدرس؟',
      options: [
        'اختيار وسيلة تعليمية منفردة دون تخطيط.',
        'عملية منهجية تترجم مبادئ التعلم والتعليم إلى محددات للأنشطة والمواد التعليمية.',
        'اختبار نهائي يُستخدم بعد التدريس فقط.',
        'ترتيب أثاث قاعة التعلم.'
      ],
      correct: 1,
      feedbackCorrect: 'جوهر المفهوم عملية منهجية تربط مبادئ التعلم والتعليم بالأنشطة والمواد التعليمية.',
      feedbackWrong: 'راجع التعريف: التصميم التعليمي لا يقتصر على وسيلة أو اختبار، بل يترجم المبادئ إلى أنشطة ومواد ضمن تخطيط منهجي.'
    },
    {
      id: 'steps',
      question: 'بعد تحديد السلوك المدخلي في تسلسل الخطوات التسع، ما الخطوة التالية؟',
      options: [
        'كتابة الأهداف الأدائية.',
        'تطوير المواد التعليمية واختبارها.',
        'تنظيم المحتوى التعليمي.',
        'تصميم التقويم التكويني وتنفيذه.'
      ],
      correct: 0,
      feedbackCorrect: 'تأتي كتابة الأهداف الأدائية رابعًا، بعد تحديد الهدف وتحليل المحتوى وتحديد السلوك المدخلي.',
      feedbackWrong: 'تذكّر الترتيب: تحديد الهدف، تحليل المحتوى، تحديد السلوك المدخلي، ثم كتابة الأهداف الأدائية.'
    },
    {
      id: 'implementation',
      question: 'أي موقف يعبّر عن مرحلة التنفيذ في نموذج ADDIE؟',
      options: [
        'تحليل خصائص المتعلمين والبيئة التعليمية.',
        'إنتاج مادة تعليمية ومراجعتها قبل الاستخدام.',
        'تطبيق المواد في البيئة التعليمية، وتوجيه المتعلمين ومتابعة تقدمهم.',
        'قياس جودة المادة بعد اكتمال تطبيقها واتخاذ قرار اعتمادها أو تعديلها.'
      ],
      correct: 2,
      feedbackCorrect: 'التنفيذ هو تطبيق المواد في البيئة الفعلية مع توجيه المتعلمين ومتابعة تقدمهم.',
      feedbackWrong: 'ميّز بين إنتاج المادة في التطوير، وتطبيقها في التنفيذ، وقياس فاعليتها في التقويم.'
    }
  ];

  const examQuestions = [
    {
      q: 'ما الوصف الأقرب للتصميم التعليمي؟',
      options: ['عملية منهجية لترجمة مبادئ التعلم والتعليم إلى محددات للأنشطة والمواد.', 'جمع مواد تعليمية من دون ترتيب.', 'تقويم ختامي فقط.', 'استخدام التقنية لذاتها.'],
      correct: 0,
      why: 'هذا هو التعريف المحوري الوارد في المقرر.'
    },
    {
      q: 'أي خيار يبين أثر التخطيط في انتباه المتعلم؟',
      options: ['إخفاء أهداف التعلم.', 'توجيه انتباه المتعلم نحو الأهداف التعليمية.', 'إلغاء تنظيم المحتوى.', 'استبدال التعلم بالتقويم.'],
      correct: 1,
      why: 'توجيه انتباه المتعلم إلى الأهداف من فوائد التصميم التعليمي.'
    },
    {
      q: 'يستعد معلم للدرس قبل تطبيقه بدل الارتجال في كل خطوة. أي فائدة قد تظهر مباشرة؟',
      options: ['توفير الوقت والجهد.', 'إلغاء الحاجة إلى المواد التعليمية.', 'حذف الأهداف الأدائية.', 'الاستغناء عن المتعلمين.'],
      correct: 0,
      why: 'التخطيط المنظم يساعد على توفير الوقت والجهد ويقلل التوتر الناتج عن الطرق العشوائية.'
    },
    {
      q: 'يريد المصمم تحديد عناصر الدرس ومفاهيمه قبل بناء الأنشطة. ما الخطوة المناسبة؟',
      options: ['تحليل المحتوى التعليمي.', 'التنفيذ.', 'التقويم الختامي.', 'تطوير المواد.'],
      correct: 0,
      why: 'تحليل المحتوى يسبق تنظيمه وتطوير المواد المرتبطة به.'
    },
    {
      q: 'يفحص المصمم معارف المتعلمين السابقة ومهاراتهم قبل تخطيط التعليم. ما الخطوة التي ينجزها؟',
      options: ['تحديد السلوك المدخلي.', 'تنظيم المحتوى.', 'التقويم الختامي.', 'تطوير الوسائط.'],
      correct: 0,
      why: 'تحديد السلوك المدخلي يتناول مستوى المتعلم قبل بدء التعلم.'
    },
    {
      q: 'أي خطوة تحول توقعات التعلم إلى عبارات تصف أداءً مطلوبًا من المتعلم؟',
      options: ['كتابة الأهداف الأدائية.', 'تحليل السياق فقط.', 'تنفيذ المادة.', 'مراجعة الأخطاء التقنية.'],
      correct: 0,
      why: 'الأهداف الأدائية تصف الأداء المتوقع بعد التعلم.'
    },
    {
      q: 'ما الغرض من تطوير الاختبارات محكية المرجع ضمن خطوات التصميم؟',
      options: ['قياس تعلم مرتبط بالأهداف المحددة.', 'اختيار ألوان الرسوم.', 'تحديد مكان جلوس المعلم.', 'استبدال تحليل المحتوى.'],
      correct: 0,
      why: 'الاختبارات محكية المرجع ترتبط بقياس تحقق التعلم في ضوء الأهداف المحددة.'
    },
    {
      q: 'ما العبارة الصحيحة عن نماذج التصميم التعليمي؟',
      options: ['تتطابق جميعها في البساطة والترتيب.', 'تختلف في التعقيد والبساطة وترتيب المراحل.', 'لا ترتبط بتحسين التعليم.', 'تقتصر على مرحلة التقويم.'],
      correct: 1,
      why: 'يذكر المقرر أن النماذج تختلف في درجات التعقيد والبساطة وترتيب المراحل.'
    },
    {
      q: 'يحوّل المصمم الخطة إلى مادة تعليمية ثم يراجعها ويختبرها بحثًا عن أخطاء. أي مرحلة من ADDIE؟',
      options: ['التحليل.', 'التصميم.', 'التطوير.', 'التنفيذ.'],
      correct: 2,
      why: 'إنتاج المحتوى ومراجعته واختباره من مهام مرحلة التطوير.'
    },
    {
      q: 'ما الفرق الأدق بين التقويم التكويني والختامي؟',
      options: ['كلاهما يحدث قبل التصميم.', 'التكويني يرافق مراحل التصميم، والختامي يأتي بعد التطبيق لقياس الفاعلية والجودة.', 'الختامي يسبق إنتاج المادة.', 'التكويني لا يرتبط بالمراجعة.'],
      correct: 1,
      why: 'التقويم التكويني يرافق التصميم، بينما يقيس الختامي فاعلية المادة بعد تطبيقها ويدعم قرار اعتمادها أو تعديلها.'
    }
  ];

  const $ = (id) => document.getElementById(id);
  const video = $('lessonVideo');
  const overlay = $('lessonOverlay');
  const shade = $('screenShade');
  const fill = $('progressFill');
  const progressTrack = document.querySelector('.progress-track');
  const playButton = $('playButton');
  const num = (n) => new Intl.NumberFormat('ar-u-nu-arab').format(n);
  const arabicDigits = (value) => String(value).replace(/[0-9]/g, (digit) => '٠١٢٣٤٥٦٧٨٩'[Number(digit)]);
  const formatTime = (seconds) => {
    if (!Number.isFinite(seconds)) return '--:--';
    const s = Math.max(0, Math.floor(seconds));
    return `${num(Math.floor(s / 60))}:${arabicDigits(String(s % 60).padStart(2, '0'))}`;
  };
  let timeline = null;
  let checkpointIndex = 0;
  let checkpointSelection = null;
  let examAnswers = Array(examQuestions.length).fill(null);
  let examIndex = 0;
  let examSubmitted = false;
  let locked = false;

  function showOverlay(html) {
    overlay.innerHTML = html;
    overlay.hidden = false;
    shade.hidden = false;
    document.body.classList.add('question-open');
    overlay.scrollTop = 0;
  }
  function hideOverlay() {
    overlay.hidden = true;
    shade.hidden = true;
    document.body.classList.remove('question-open');
    overlay.innerHTML = '';
  }
  function updateProgress() {
    const duration = timeline?.duration || video.duration || 0;
    const t = video.currentTime || 0;
    const percent = duration ? Math.min(100, (t / duration) * 100) : 0;
    fill.style.width = `${percent}%`;
    progressTrack.setAttribute('aria-valuenow', String(Math.round(percent)));
    $('currentTime').textContent = formatTime(t);
    $('duration').textContent = formatTime(duration);
    const scene = timeline?.scenes?.find((s) => t >= s.start && t < s.end) || timeline?.scenes?.[timeline.scenes.length - 1];
    if (scene) $('sceneLabel').textContent = `المشهد ${num(scene.scene)} من ${num(timeline.scenes.length)}`;
  }
  function setPlaybackButton() {
    const playing = !video.paused && !video.ended;
    playButton.textContent = playing ? 'إيقاف مؤقت' : 'تشغيل';
    playButton.setAttribute('aria-label', playing ? 'إيقاف مؤقت' : 'تشغيل الفيديو');
  }
  function answerOptions(question, selected, disabled = false, showCorrect = false) {
    return question.options.map((label, i) => {
      const classes = ['option-button'];
      if (selected === i) classes.push('selected');
      if (showCorrect && i === question.correct) classes.push('is-correct');
      if (showCorrect && selected === i && selected !== question.correct) classes.push('is-wrong');
      const mark = showCorrect && i === question.correct ? '✓' : (selected === i ? '✓' : '○');
      return `<button type="button" class="${classes.join(' ')}" data-option="${i}" ${disabled ? 'disabled' : ''}><span class="option-marker" aria-hidden="true">${mark}</span><span>${label}</span></button>`;
    }).join('');
  }

  function showCheckpoint(cp) {
    video.pause();
    checkpointSelection = { cp, selected: null };
    const q = checkpointQuestions.find((item) => item.id === cp.id);
    if (!q) {
      showFatal('تعذر تحميل سؤال هذه المحطة. أغلقي الصفحة وافتحيها مجددًا أو تواصلي مع منسق المقرر.');
      return;
    }
    showOverlay(`<article class="overlay-card checkpoint-card">
      <div class="overlay-top"><span class="overline">توقف تفاعلي · ${num(checkpointIndex + 1)} من ${num(checkpointQuestions.length)}</span><span class="question-counter">أجيبي للمتابعة</span></div>
      <h3>${q.question}</h3>
      <div class="options-list" id="checkpointOptions">${answerOptions(q, null)}</div>
      <div id="checkpointFeedback" aria-live="polite"></div>
      <div class="overlay-actions"><button id="continueButton" class="action-button primary" type="button" disabled>تابعي المشاهدة</button><button id="replayButton" class="action-button secondary" type="button" disabled>أعيدي المقطع</button></div>
      <p class="overlay-help">اختاري إجابة؛ ستظهر تغذية راجعة توضيحية قبل استئناف الفيديو.</p>
    </article>`);
    overlay.querySelectorAll('[data-option]').forEach((button) => button.addEventListener('click', () => {
      const chosen = Number(button.dataset.option);
      checkpointSelection.selected = chosen;
      const correct = chosen === q.correct;
      overlay.querySelector('#checkpointOptions').innerHTML = answerOptions(q, chosen, false, true);
      overlay.querySelectorAll('[data-option]').forEach((b) => b.addEventListener('click', () => {
        checkpointSelection.selected = Number(b.dataset.option);
        renderCheckpointChoice(q);
      }));
      renderCheckpointChoice(q);
    }));
  }
  function renderCheckpointChoice(q) {
    const chosen = checkpointSelection?.selected;
    if (chosen == null) return;
    const correct = chosen === q.correct;
    overlay.querySelector('#checkpointOptions').innerHTML = answerOptions(q, chosen, false, true);
    overlay.querySelectorAll('[data-option]').forEach((button) => button.addEventListener('click', () => {
      checkpointSelection.selected = Number(button.dataset.option);
      renderCheckpointChoice(q);
    }));
    const feedback = overlay.querySelector('#checkpointFeedback');
    feedback.innerHTML = `<div class="feedback-box ${correct ? 'correct' : 'wrong'}"><strong>${correct ? 'إجابة صحيحة' : 'إجابة غير صحيحة'}</strong>${correct ? q.feedbackCorrect : q.feedbackWrong}</div>`;
    overlay.querySelector('#continueButton').disabled = false;
    overlay.querySelector('#replayButton').disabled = false;
  }
  function resumeFromCheckpoint(replay) {
    const cp = checkpointSelection?.cp;
    if (!cp || checkpointSelection.selected == null) return;
    checkpointIndex += 1;
    locked = false;
    hideOverlay();
    video.currentTime = replay ? Math.max(0, cp.rewindTo) : Math.min(video.duration || cp.time + .03, cp.time + .04);
    video.play().catch(() => { playButton.textContent = 'تشغيل'; });
  }

  function showExamQuestion() {
    const q = examQuestions[examIndex];
    const answered = examAnswers.filter((a) => a !== null).length;
    const selected = examAnswers[examIndex];
    const isLastQuestion = examIndex === examQuestions.length - 1;
    const canAdvance = selected !== null && (!isLastQuestion || examAnswers.every((a) => a !== null));
    showOverlay(`<article class="overlay-card exam-card">
      <div class="overlay-top"><span class="overline">الاختبار الختامي</span><span class="question-counter">السؤال ${num(examIndex + 1)} من ${num(examQuestions.length)}</span></div>
      <div class="exam-progress"><span>أجبتِ عن ${num(answered)} من ${num(examQuestions.length)}</span><div class="exam-mini-track"><span style="width:${answered / examQuestions.length * 100}%"></span></div></div>
      <h3>${q.q}</h3>
      <div class="options-list" id="examOptions">${answerOptions(q, selected)}</div>
      <div class="overlay-actions">
        <button id="examPrev" class="action-button secondary" type="button" ${examIndex === 0 ? 'disabled' : ''}>السابق</button>
        <button id="examNext" class="action-button primary" type="button" ${canAdvance ? '' : 'disabled'}>${isLastQuestion ? 'تسليم الاختبار' : 'السؤال التالي'}</button>
      </div>
      <p class="overlay-help">يمكنك تغيير الإجابة قبل التسليم. لا يُسلّم الاختبار حتى تجيبي عن الأسئلة العشرة.</p>
    </article>`);
    overlay.querySelectorAll('[data-option]').forEach((button) => button.addEventListener('click', () => {
      examAnswers[examIndex] = Number(button.dataset.option);
      showExamQuestion();
    }));
    $('examPrev').addEventListener('click', () => { if (examIndex > 0) { examIndex -= 1; showExamQuestion(); } });
    $('examNext').addEventListener('click', () => {
      if (examAnswers[examIndex] === null) return;
      if (examIndex < examQuestions.length - 1) {
        examIndex += 1;
        showExamQuestion();
      } else if (examAnswers.every((a) => a !== null)) {
        examSubmitted = true;
        showExamResults();
      } else {
        const firstEmpty = examAnswers.findIndex((a) => a === null);
        examIndex = firstEmpty;
        showExamQuestion();
      }
    });
  }
  function showExamResults() {
    const score = examAnswers.reduce((sum, answer, i) => sum + (answer === examQuestions[i].correct ? 1 : 0), 0);
    const review = examQuestions.map((q, i) => {
      const isCorrect = examAnswers[i] === q.correct;
      return `<div class="review-item ${isCorrect ? 'good' : 'bad'}"><strong>${num(i + 1)}. ${q.q}</strong><span>إجابتك: ${q.options[examAnswers[i]]}</span><br><span>الإجابة الصحيحة: ${q.options[q.correct]}</span><br><span>توضيح: ${q.why}</span></div>`;
    }).join('');
    const note = score >= 8 ? 'أداء متميز؛ راجعي الإجابات لتثبيت المفاهيم.' : score >= 5 ? 'نتيجة جيدة؛ راجعي التفسيرات لتعزيز فهمك.' : 'راجعي الإجابات والتفسيرات، ثم أعيدي المحاولة.';
    showOverlay(`<article class="overlay-card results-card">
      <div class="overlay-top"><span class="overline">اكتمل الاختبار</span><span class="question-counter">مراجعة الإجابات</span></div>
      <div class="score-box"><div class="score-number">${num(score)} / ${num(10)}</div><p><strong>نتيجتك من ١٠</strong><br>${note}</p></div>
      <div class="review-list">${review}</div>
      <div class="overlay-actions"><button id="retryExam" class="action-button primary" type="button">إعادة الاختبار</button><button id="replayLesson" class="action-button secondary" type="button">إعادة الدرس</button></div>
    </article>`);
    $('retryExam').addEventListener('click', () => {
      examAnswers = Array(examQuestions.length).fill(null);
      examIndex = 0;
      examSubmitted = false;
      showExamQuestion();
    });
    $('replayLesson').addEventListener('click', () => {
      checkpointIndex = 0;
      checkpointSelection = null;
      examAnswers = Array(examQuestions.length).fill(null);
      examIndex = 0;
      examSubmitted = false;
      locked = false;
      hideOverlay();
      video.currentTime = 0;
      video.play().catch(() => {});
    });
  }
  function showFatal(text) {
    video.pause();
    locked = true;
    showOverlay(`<article class="overlay-card"><div class="overlay-top"><span class="overline">تعذر بدء المشغّل</span></div><h3>نحتاج إلى إعادة تحميل محتوى الدرس</h3><p>${text}</p><div class="overlay-actions"><button class="action-button primary" type="button" onclick="location.reload()">إعادة التحميل</button></div></article>`);
  }
  function showFatalOutside(text) {
    const el = $('videoError');
    el.textContent = text;
    el.hidden = false;
  }
  function loadTimeline() {
    fetch('assets/timeline.json', { cache: 'no-store' })
      .then((response) => {
        if (!response.ok) throw new Error('timeline');
        return response.json();
      })
      .then((data) => {
        if (!Array.isArray(data.checkpoints) || data.checkpoints.length !== checkpointQuestions.length || !Array.isArray(data.scenes) || !data.duration) throw new Error('shape');
        timeline = data;
        video.src = 'video/lesson.mp4';
        video.load();
        updateProgress();
      })
      .catch(() => showFatalOutside('لم يُعثر على جدول التوقيت أو ملفات الفيديو. افتحي المشروع عبر خادم محلي أو استضيفي مجلد المشروع كاملًا؛ راجعي README للتشغيل.'));
  }

  playButton.addEventListener('click', () => {
    if (locked) return;
    if (video.paused) video.play().catch(() => {});
    else video.pause();
  });
  $('muteButton').addEventListener('click', (event) => {
    video.muted = !video.muted;
    event.currentTarget.textContent = video.muted ? 'إلغاء الكتم' : 'الصوت';
    event.currentTarget.setAttribute('aria-label', video.muted ? 'إلغاء كتم الصوت' : 'كتم الصوت');
  });
  $('fullscreenButton').addEventListener('click', () => {
    const shell = $('videoShell');
    if (document.fullscreenElement) document.exitFullscreen?.();
    else (shell.requestFullscreen?.() || video.webkitEnterFullscreen?.());
  });
  video.addEventListener('loadedmetadata', updateProgress);
  video.addEventListener('timeupdate', () => {
    updateProgress();
    if (!timeline || locked || checkpointIndex >= timeline.checkpoints.length) return;
    const cp = timeline.checkpoints[checkpointIndex];
    if (video.currentTime >= cp.time - .08) {
      video.currentTime = cp.time;
      locked = true;
      showCheckpoint(cp);
    }
  });
  video.addEventListener('play', setPlaybackButton);
  video.addEventListener('pause', setPlaybackButton);
  video.addEventListener('ended', () => {
    if (examSubmitted) return;
    locked = true;
    showExamQuestion();
  });
  video.addEventListener('error', () => {
    if (timeline) showFatalOutside('تعذر تحميل video/lesson.mp4. تأكدي من نسخ حزمة المشروع كاملة ومن تشغيلها عبر خادم HTTP محلي أو استضافتها على GitHub Pages.');
  });
  overlay.addEventListener('click', (event) => {
    if (event.target.id === 'continueButton') resumeFromCheckpoint(false);
    if (event.target.id === 'replayButton') resumeFromCheckpoint(true);
  });
  document.addEventListener('keydown', (event) => {
    if (event.code === 'Space' && !overlay.hidden && !overlay.contains(document.activeElement)) event.preventDefault();
  });
  video.addEventListener('contextmenu', (event) => event.preventDefault());
  loadTimeline();
})();
