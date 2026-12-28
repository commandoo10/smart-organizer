<!DOCTYPE html>
<html lang="ar" dir="rtl" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>منظّم مذاكرة تالتة ثانوي — خطة 30 يوم</title>

  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet" />
  <script src="https://unpkg.com/lucide@latest"></script>

  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: { cairo: ['Cairo', 'Tajawal', 'sans-serif'] },
          colors: {
            physics: '#3b82f6',
            chemistry: '#a855f7',
            biology: '#10b981',
            math: '#06b6d4',
            arabic: '#f59e0b',
            english: '#f43f5e',
          }
        }
      }
    };
  </script>

  <style>
    * { box-sizing: border-box; }
    body { font-family: 'Cairo', 'Tajawal', sans-serif; transition: background-color 0.35s ease, color 0.35s ease; overflow-x: hidden; }
    .bg-mesh-dark {
      background-color: #070b14;
      background-image:
        radial-gradient(at 15% 15%, rgba(59, 130, 246, 0.14) 0px, transparent 45%),
        radial-gradient(at 85% 20%, rgba(168, 85, 247, 0.12) 0px, transparent 45%),
        radial-gradient(at 50% 85%, rgba(16, 185, 129, 0.10) 0px, transparent 50%);
      background-attachment: fixed;
    }
    .bg-mesh-light {
      background-color: #f3f6fc;
      background-image:
        radial-gradient(at 10% 10%, rgba(59, 130, 246, 0.10) 0px, transparent 45%),
        radial-gradient(at 90% 15%, rgba(168, 85, 247, 0.08) 0px, transparent 45%),
        radial-gradient(at 50% 90%, rgba(16, 185, 129, 0.08) 0px, transparent 50%);
      background-attachment: fixed;
    }
    .glass-card { backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); transition: transform 0.2s ease, box-shadow 0.25s ease, border-color 0.25s ease; }
    .dark .glass-card { background: rgba(15, 23, 42, 0.65); border: 1px solid rgba(148, 163, 184, 0.14); box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35); }
    html:not(.dark) .glass-card { background: rgba(255, 255, 255, 0.78); border: 1px solid rgba(148, 163, 184, 0.28); box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06); }
    ::-webkit-scrollbar { width: 7px; height: 7px; }
    ::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.35); border-radius: 999px; }
    @keyframes fadeInUp { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
    .animate-in { animation: fadeInUp 0.28s ease-out forwards; }
    .task-check {
      appearance: none; -webkit-appearance: none; width: 22px; height: 22px; border-radius: 7px;
      border: 2px solid rgba(148, 163, 184, 0.5); display: grid; place-content: center; cursor: pointer; flex-shrink: 0;
    }
    .task-check:checked { background-color: #10b981; border-color: #10b981; }
    .task-check:checked::after { content: '✓'; color: #fff; font-size: 13px; font-weight: 800; line-height: 1; }
    .day-pill { transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1); }
    .day-pill:hover { transform: translateY(-2px); }
    .day-pill-active { border-color: #3b82f6 !important; box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.35), 0 8px 20px rgba(59, 130, 246, 0.22); }
    .modal-backdrop { backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px); }
  </style>
</head>

<body class="bg-mesh-dark text-slate-900 dark:text-slate-100 min-h-screen">

  <!-- Toast -->
  <div id="toast" class="fixed bottom-5 left-1/2 -translate-x-1/2 z-50 hidden px-5 py-3 rounded-2xl glass-card text-sm font-bold shadow-2xl items-center gap-2 border border-emerald-500/40 text-emerald-600 dark:text-emerald-300">
    <i data-lucide="check-circle-2" class="w-4 h-4"></i>
    <span id="toastText">تم الحفظ بنجاح</span>
  </div>

  <!-- Confirm Modal -->
  <div id="confirmModal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-950/60 modal-backdrop">
    <div class="glass-card rounded-3xl w-full max-w-md p-6 animate-in">
      <div class="flex items-center gap-3 mb-3">
        <div class="w-11 h-11 rounded-2xl bg-rose-500/15 text-rose-500 flex items-center justify-center">
          <i data-lucide="alert-triangle" class="w-6 h-6"></i>
        </div>
        <h3 id="confirmTitle" class="text-lg font-extrabold">تأكيد الإجراء</h3>
      </div>
      <p id="confirmMessage" class="text-sm text-slate-600 dark:text-slate-300 leading-relaxed mb-6">هل أنت متأكد؟</p>
      <div class="flex items-center gap-3 justify-end">
        <button id="confirmCancelBtn" class="px-4 py-2.5 rounded-xl text-sm font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition">إلغاء</button>
        <button id="confirmOkBtn" class="px-5 py-2.5 rounded-xl text-sm font-bold bg-rose-600 hover:bg-rose-700 text-white shadow-lg shadow-rose-600/25 transition">تأكيد</button>
      </div>
    </div>
  </div>

  <div class="max-w-7xl mx-auto px-3 sm:px-5 lg:px-6 py-5 sm:py-7 space-y-6">

    <!-- Header -->
    <header class="glass-card rounded-3xl p-4 sm:p-6 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
      <div class="flex items-center gap-3.5">
        <div class="w-12 h-12 sm:w-14 sm:h-14 rounded-2xl bg-gradient-to-br from-blue-500 via-indigo-500 to-purple-600 flex items-center justify-center text-white shadow-lg shadow-blue-500/30 flex-shrink-0">
          <i data-lucide="graduation-cap" class="w-7 h-7 sm:w-8 sm:h-8"></i>
        </div>
        <div>
          <h1 class="text-xl sm:text-2xl font-black tracking-tight bg-gradient-to-l from-blue-500 via-indigo-400 to-purple-400 bg-clip-text text-transparent">
            منظّم مذاكرة تالتة ثانوي
          </h1>
          <p class="text-xs sm:text-sm text-slate-600 dark:text-slate-400 font-medium mt-0.5">
            خطة الـ 30 يوم للتركيز والإنجاز — فيزياء • كيمياء • أحياء • رياضيات • عربي • إنجليزي
          </p>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2 sm:gap-3">
        <button id="reloadBacklogBtn" class="px-3.5 py-2.5 rounded-2xl bg-blue-500/15 hover:bg-blue-500/25 text-blue-600 dark:text-blue-400 border border-blue-500/25 transition flex items-center gap-2 text-xs sm:text-sm font-bold">
          <i data-lucide="download-cloud" class="w-4 h-4"></i>
          <span>إعادة تحميل جدول المتراكم</span>
        </button>

        <button id="themeToggleBtn" title="تبديل الوضع الليلي/النهاري" class="p-2.5 sm:px-4 sm:py-2.5 rounded-2xl bg-slate-200/70 dark:bg-slate-800/90 hover:bg-slate-300/80 dark:hover:bg-slate-700/80 transition flex items-center gap-2 text-sm font-bold">
          <i id="themeIcon" data-lucide="sun" class="w-4 h-4 text-amber-500"></i>
          <span id="themeLabel" class="hidden sm:inline">الوضع النهاري</span>
        </button>

        <button id="resetAllBtn" class="px-3.5 py-2.5 rounded-2xl bg-rose-500/10 hover:bg-rose-500/20 text-rose-600 dark:text-rose-400 border border-rose-500/20 transition flex items-center gap-2 text-xs sm:text-sm font-bold">
          <i data-lucide="rotate-ccw" class="w-4 h-4"></i>
          <span>مسح الكل / إعادة ضبط</span>
        </button>
      </div>
    </header>

    <!-- Tabs -->
    <nav class="glass-card rounded-2xl p-1.5 flex items-center gap-2 max-w-md mx-auto sm:mx-0">
      <button id="navPlannerBtn" onclick="switchMainTab('planner')" class="flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 bg-gradient-to-l from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-600/25">
        <i data-lucide="calendar-days" class="w-4 h-4"></i>
        <span>خطة الـ 30 يوم</span>
      </button>
      <button id="navLessonsBtn" onclick="switchMainTab('lessons')" class="flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 text-slate-600 dark:text-slate-300 hover:bg-slate-200/70 dark:hover:bg-slate-800/70">
        <i data-lucide="book-open-check" class="w-4 h-4"></i>
        <span>دروسي ومواعيدها</span>
        <span id="navBacklogCount" class="hidden text-[10px] font-black px-2 py-0.5 rounded-full bg-rose-500 text-white">0</span>
      </button>
    </nav>

    <!-- Planner View -->
    <div id="plannerView" class="space-y-6">
      <section class="grid grid-cols-1 xl:grid-cols-12 gap-5">
        <div class="xl:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-6">
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-center justify-between gap-3">
              <div>
                <p class="text-xs font-bold text-slate-500 dark:text-slate-400">نسبة الإنجاز الكلية</p>
                <p id="overallPercentText" class="text-2xl sm:text-3xl font-black text-blue-600 dark:text-blue-400 mt-1">0%</p>
                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">من خطة الـ 30 يوم</p>
              </div>
              <div class="relative w-16 h-16 flex-shrink-0">
                <svg class="w-16 h-16 -rotate-90" viewBox="0 0 64 64">
                  <circle cx="32" cy="32" r="26" fill="none" stroke="currentColor" stroke-width="6" class="text-slate-200 dark:text-slate-800"></circle>
                  <circle id="overallRing" cx="32" cy="32" r="26" fill="none" stroke="url(#gradOverall)" stroke-width="6" stroke-linecap="round" stroke-dasharray="163.36" stroke-dashoffset="163.36" class="transition-all duration-500"></circle>
                  <defs>
                    <linearGradient id="gradOverall" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stop-color="#3b82f6" />
                      <stop offset="100%" stop-color="#10b981" />
                    </linearGradient>
                  </defs>
                </svg>
                <div class="absolute inset-0 flex items-center justify-center"><i data-lucide="trending-up" class="w-5 h-5 text-blue-500"></i></div>
              </div>
            </div>

            <div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-center justify-between gap-3">
              <div>
                <p class="text-xs font-bold text-slate-500 dark:text-slate-400">المهام المكتملة</p>
                <p id="completedCountText" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">0 / 0</p>
                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">مهمة ومحاضرة</p>
              </div>
              <div class="w-12 h-12 rounded-2xl bg-emerald-500/15 text-emerald-500 flex items-center justify-center flex-shrink-0"><i data-lucide="check-check" class="w-6 h-6"></i></div>
            </div>

            <div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-center justify-between gap-3">
              <div>
                <p class="text-xs font-bold text-slate-500 dark:text-slate-400">سلسلة الالتزام</p>
                <p class="text-2xl sm:text-3xl font-black text-amber-500 mt-1"><span id="streakCountText">0</span> <span class="text-sm font-bold">يوم</span></p>
                <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">أيام متتالية بإنجاز</p>
              </div>
              <div class="w-12 h-12 rounded-2xl bg-amber-500/15 text-amber-500 flex items-center justify-center flex-shrink-0"><i data-lucide="flame" class="w-6 h-6"></i></div>
            </div>
          </div>

          <div>
            <div class="flex items-center justify-between mb-3">
              <h2 class="text-sm font-extrabold flex items-center gap-2"><i data-lucide="bar-chart-3" class="w-4 h-4 text-indigo-500"></i><span>تقدّم المواد الدراسية</span></h2>
              <span class="text-[11px] text-slate-500 dark:text-slate-400 font-semibold">يُحدَّث تلقائيًا مع كل مهمة</span>
            </div>
            <div id="subjectProgressContainer" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-3"></div>
          </div>
        </div>

        <!-- Pomodoro -->
        <div class="xl:col-span-4 glass-card rounded-3xl p-5 sm:p-6 flex flex-col justify-between">
          <div class="flex items-center justify-between mb-3">
            <div class="flex items-center gap-2">
              <div class="w-8 h-8 rounded-xl bg-rose-500/15 text-rose-500 flex items-center justify-center"><i data-lucide="timer" class="w-4 h-4"></i></div>
              <h2 class="text-sm sm:text-base font-extrabold">مؤقت التركيز (بومودورو)</h2>
            </div>
            <span id="pomodoroModeBadge" class="text-[11px] font-bold px-2.5 py-1 rounded-full bg-blue-500/15 text-blue-600 dark:text-blue-400">مذاكرة</span>
          </div>

          <div class="grid grid-cols-2 gap-2 p-1 rounded-2xl bg-slate-200/70 dark:bg-slate-900/70 mb-4">
            <button id="pomoFocusTab" class="py-1.5 rounded-xl text-xs font-extrabold transition bg-white dark:bg-slate-800 shadow-sm text-blue-600 dark:text-blue-400">جلسة تركيز</button>
            <button id="pomoBreakTab" class="py-1.5 rounded-xl text-xs font-extrabold transition text-slate-600 dark:text-slate-400">استراحة قصيرة</button>
          </div>

          <div class="flex flex-col items-center justify-center my-2">
            <div id="timerDisplay" class="text-5xl sm:text-6xl font-black tracking-wider tabular-nums">25:00</div>
            <div class="w-full h-2 rounded-full bg-slate-200 dark:bg-slate-800 mt-4 overflow-hidden">
              <div id="timerProgressBar" class="h-full bg-gradient-to-l from-blue-500 to-indigo-500 rounded-full transition-all duration-500" style="width: 100%"></div>
            </div>
          </div>

          <div class="grid grid-cols-2 gap-2.5 my-4">
            <label class="flex items-center justify-between gap-2 px-3 py-1.5 rounded-xl bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50 text-[11px] font-bold">
              <span class="text-slate-500 dark:text-slate-400">تركيز (د)</span>
              <input id="focusMinutesInput" type="number" min="1" max="120" value="25" class="w-12 bg-transparent text-center font-black focus:outline-none" />
            </label>
            <label class="flex items-center justify-between gap-2 px-3 py-1.5 rounded-xl bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50 text-[11px] font-bold">
              <span class="text-slate-500 dark:text-slate-400">راحة (د)</span>
              <input id="breakMinutesInput" type="number" min="1" max="60" value="5" class="w-12 bg-transparent text-center font-black focus:outline-none" />
            </label>
          </div>

          <div class="flex items-center gap-2">
            <button id="timerStartPauseBtn" class="flex-1 py-2.5 rounded-2xl bg-gradient-to-l from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-extrabold text-sm shadow-lg shadow-blue-600/25 transition flex items-center justify-center gap-2">
              <i id="timerPlayIcon" data-lucide="play" class="w-4 h-4"></i>
              <span id="timerStartLabel">ابدأ</span>
            </button>
            <button id="timerResetBtn" title="إعادة ضبط المؤقت" class="p-2.5 rounded-2xl bg-slate-200/80 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition">
              <i data-lucide="refresh-cw" class="w-4 h-4"></i>
            </button>
          </div>
        </div>
      </section>

      <!-- 30 Days Grid -->
      <section class="glass-card rounded-3xl p-5 sm:p-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
          <div>
            <h2 class="text-base sm:text-lg font-extrabold flex items-center gap-2"><i data-lucide="calendar-days" class="w-5 h-5 text-blue-500"></i><span>خريطة الـ 30 يوم</span></h2>
            <p class="text-xs text-slate-500 dark:text-slate-400 mt-0.5">اضغط على أي يوم لفتح خطته التفصيلية وإضافة أو تعديل المهام</p>
          </div>
          <div class="flex items-center gap-3 text-[11px] font-bold text-slate-500 dark:text-slate-400">
            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-emerald-500 inline-block"></span> مكتمل</span>
            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-amber-500 inline-block"></span> جاري</span>
            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-slate-400/50 inline-block"></span> فارغ</span>
          </div>
        </div>
        <div id="daysGrid" class="grid grid-cols-3 sm:grid-cols-5 md:grid-cols-6 lg:grid-cols-10 gap-2.5"></div>
      </section>

      <!-- Selected Day Workspace -->
      <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        <div class="lg:col-span-4 glass-card rounded-3xl p-5 sm:p-6 lg:sticky lg:top-5">
          <div class="flex items-center justify-between mb-4">
            <h3 id="formHeading" class="text-base font-extrabold flex items-center gap-2">
              <i data-lucide="plus-circle" class="w-5 h-5 text-blue-500"></i>
              <span>إضافة مهمة — <span id="formDayLabel" class="text-blue-500">اليوم 1</span></span>
            </h3>
            <button id="cancelEditBtn" class="hidden text-xs font-bold text-rose-500 hover:underline">إلغاء التعديل</button>
          </div>

          <form id="taskForm" class="space-y-3.5">
            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">عنوان المهمة / المحاضرة *</label>
              <input id="taskTitleInput" type="text" required placeholder="مثال: مراجعة الفصل الأول + حل 20 سؤال"
                class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-medium" />
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المادة</label>
                <select id="taskSubjectInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                  <option value="فيزياء">⚡ فيزياء</option>
                  <option value="كيمياء">🧪 كيمياء</option>
                  <option value="أحياء">🧬 أحياء</option>
                  <option value="رياضيات">📐 رياضيات</option>
                  <option value="عربي">📖 عربي</option>
                  <option value="إنجليزي">🌍 إنجليزي</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">نوع المهمة</label>
                <select id="taskTypeInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                  <option value="محاضرة جديدة">محاضرة جديدة</option>
                  <option value="مراجعة">مراجعة</option>
                  <option value="حل واجب">حل واجب</option>
                  <option value="المتراكم">المتراكم</option>
                </select>
              </div>
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المدة التقديرية (اختياري)</label>
              <div class="space-y-2 p-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70">
                <div class="grid grid-cols-2 gap-2">
                  <select id="taskDurationHoursSelect" class="px-2.5 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold">
                    <option value="">بدون ساعات</option>
                    <option value="1">ساعة واحدة</option>
                    <option value="1.5">ساعة ونصف</option>
                    <option value="2">ساعتان</option>
                    <option value="3">3 ساعات</option>
                    <option value="4">4 ساعات</option>
                    <option value="5">5 ساعات</option>
                    <option value="6">6 ساعات</option>
                    <option value="7">7 ساعات</option>
                    <option value="8">8 ساعات</option>
                  </select>
                  <select id="taskDurationMinutesSelect" class="px-2.5 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold">
                    <option value="">بدون دقائق</option>
                    <option value="15">15 دقيقة</option>
                    <option value="30">30 دقيقة</option>
                    <option value="45">45 دقيقة</option>
                    <option value="60">60 دقيقة</option>
                    <option value="90">90 دقيقة</option>
                  </select>
                </div>
                <div class="flex flex-wrap gap-1.5">
                  <button type="button" data-dur="30 دقيقة" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">30 د</button>
                  <button type="button" data-dur="45 دقيقة" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">45 د</button>
                  <button type="button" data-dur="ساعة واحدة" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">1 س</button>
                  <button type="button" data-dur="ساعة ونصف" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">1.5 س</button>
                  <button type="button" data-dur="ساعتان" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">2 س</button>
                  <button type="button" data-dur="3 ساعات" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">3 س</button>
                  <button type="button" data-dur="4 ساعات" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">4 س</button>
                  <button type="button" data-dur="5 ساعات" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">5 س</button>
                  <button type="button" data-dur="6 ساعات" class="task-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-blue-500/20 hover:text-blue-500 transition">6 س</button>
                </div>
              </div>
              <input id="taskDurationInput" type="hidden" value="" />
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">ملاحظات (اختياري)</label>
              <textarea id="taskNotesInput" rows="2" placeholder="رقم الصفحة، رابط الفيديو، أو أفكار مهمة..."
                class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-medium resize-none"></textarea>
            </div>

            <button id="submitTaskBtn" type="submit" class="w-full py-3 rounded-2xl bg-gradient-to-l from-blue-600 via-indigo-600 to-purple-600 hover:opacity-95 text-white font-extrabold text-sm shadow-lg shadow-blue-600/25 transition flex items-center justify-center gap-2">
              <i data-lucide="plus" class="w-4 h-4"></i>
              <span id="submitTaskLabel">إضافة إلى خطة اليوم</span>
            </button>
          </form>
        </div>

        <div class="lg:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-5">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 border-b border-slate-200/80 dark:border-slate-700/50">
            <div>
              <div class="flex flex-wrap items-center gap-2.5">
                <h2 id="selectedDayTitle" class="text-xl sm:text-2xl font-black">اليوم 1</h2>
                <span id="selectedDayBadge" class="text-xs font-bold px-3 py-1 rounded-full bg-blue-500/15 text-blue-600 dark:text-blue-400">0 / 0 مكتمل</span>
              </div>
              <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">ركّز على إنهاء مهام اليوم قبل الانتقال لليوم التالي</p>
            </div>
            <div class="flex items-center gap-2">
              <button id="prevDayBtn" title="اليوم السابق" class="p-2.5 rounded-xl bg-slate-200/70 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition"><i data-lucide="chevron-right" class="w-4 h-4"></i></button>
              <button id="nextDayBtn" title="اليوم التالي" class="p-2.5 rounded-xl bg-slate-200/70 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition"><i data-lucide="chevron-left" class="w-4 h-4"></i></button>
            </div>
          </div>
          <div id="tasksListContainer" class="space-y-3 min-h-[200px]"></div>
        </div>
      </section>
    </div>

    <!-- Lessons View -->
    <div id="lessonsView" class="hidden space-y-6 animate-in">
      <section class="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div><p class="text-xs font-bold text-slate-500 dark:text-slate-400">إجمالي الدروس</p><p id="lessonTotalCount" class="text-2xl sm:text-3xl font-black text-blue-600 dark:text-blue-400 mt-1">0</p></div>
          <div class="w-11 h-11 rounded-2xl bg-blue-500/15 text-blue-500 flex items-center justify-center"><i data-lucide="layers" class="w-6 h-6"></i></div>
        </div>
        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3 border border-rose-500/25">
          <div><p class="text-xs font-bold text-rose-500">المتراكم (متأخر)</p><p id="lessonBacklogCount" class="text-2xl sm:text-3xl font-black text-rose-600 dark:text-rose-400 mt-1">0</p></div>
          <div class="w-11 h-11 rounded-2xl bg-rose-500/15 text-rose-500 flex items-center justify-center"><i data-lucide="alert-circle" class="w-6 h-6"></i></div>
        </div>
        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div><p class="text-xs font-bold text-emerald-600 dark:text-emerald-400">اتذاكر / خلص</p><p id="lessonCompletedCount" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">0</p></div>
          <div class="w-11 h-11 rounded-2xl bg-emerald-500/15 text-emerald-500 flex items-center justify-center"><i data-lucide="check-circle-2" class="w-6 h-6"></i></div>
        </div>
        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div><p class="text-xs font-bold text-amber-600 dark:text-amber-400">في ميعاده</p><p id="lessonUpcomingCount" class="text-2xl sm:text-3xl font-black text-amber-500 mt-1">0</p></div>
          <div class="w-11 h-11 rounded-2xl bg-amber-500/15 text-amber-500 flex items-center justify-center"><i data-lucide="clock" class="w-6 h-6"></i></div>
        </div>
      </section>

      <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        <div class="lg:col-span-4 glass-card rounded-3xl p-5 sm:p-6 lg:sticky lg:top-5">
          <div class="flex items-center justify-between mb-4">
            <h3 class="text-base font-extrabold flex items-center gap-2"><i data-lucide="calendar-plus" class="w-5 h-5 text-indigo-500"></i><span id="lessonFormHeading">إضافة درس جديد</span></h3>
            <button id="cancelLessonEditBtn" class="hidden text-xs font-bold text-rose-500 hover:underline">إلغاء التعديل</button>
          </div>

          <form id="lessonForm" class="space-y-3.5">
            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">اسم الدرس / المحاضرة *</label>
              <input id="lessonTitleInput" type="text" required placeholder="مثال: Lecture 28 - 02:00"
                class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-medium" />
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المادة</label>
                <select id="lessonSubjectInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                  <option value="فيزياء">⚡ فيزياء</option>
                  <option value="كيمياء">🧪 كيمياء</option>
                  <option value="أحياء">🧬 أحياء</option>
                  <option value="رياضيات">📐 رياضيات</option>
                  <option value="عربي">📖 عربي</option>
                  <option value="إنجليزي">🌍 إنجليزي</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">النوع</label>
                <select id="lessonSourceInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                  <option value="سنتر">سنتر</option>
                  <option value="أونلاين">أونلاين</option>
                </select>
              </div>
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">موعد الدرس الأصلي</label>
              <div class="space-y-2 p-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70">
                <div class="flex flex-wrap gap-1.5" id="lessonDaysGroup">
                  <button type="button" data-day="السبت" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">السبت</button>
                  <button type="button" data-day="الأحد" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الأحد</button>
                  <button type="button" data-day="الاثنين" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الاثنين</button>
                  <button type="button" data-day="الثلاثاء" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الثلاثاء</button>
                  <button type="button" data-day="الأربعاء" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الأربعاء</button>
                  <button type="button" data-day="الخميس" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الخميس</button>
                  <button type="button" data-day="الجمعة" class="lesson-day-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 transition">الجمعة</button>
                </div>
                <div class="grid grid-cols-3 gap-2">
                  <select id="lessonHourInput" class="px-2 py-1.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold">
                    <option value="1">1</option><option value="2" selected>2</option><option value="3">3</option>
                    <option value="4">4</option><option value="5">5</option><option value="6">6</option>
                    <option value="7">7</option><option value="8">8</option><option value="9">9</option>
                    <option value="10">10</option><option value="11">11</option><option value="12">12</option>
                  </select>
                  <select id="lessonMinuteInput" class="px-2 py-1.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold">
                    <option value="00" selected>00</option><option value="15">15</option><option value="30">30</option><option value="45">45</option>
                  </select>
                  <select id="lessonPeriodInput" class="px-2 py-1.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold">
                    <option value="م" selected>م</option><option value="ص">ص</option>
                  </select>
                </div>
                <p id="lessonSchedulePreview" class="text-[11px] font-bold text-blue-600 dark:text-blue-400">السبت 2:00 م</p>
              </div>
              <input id="lessonScheduleInput" type="hidden" value="السبت 2:00 م" />
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المدة الأصلية (اختياري)</label>
              <select id="lessonDurationInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                <option value="">غير محددة</option>
                <option value="30 دقيقة">30 دقيقة</option>
                <option value="ساعة واحدة">ساعة واحدة</option>
                <option value="ساعة ونصف">ساعة ونصف</option>
                <option value="ساعتان">ساعتان</option>
                <option value="3 ساعات">3 ساعات</option>
                <option value="4 ساعات">4 ساعات</option>
                <option value="5 ساعات">5 ساعات</option>
                <option value="6 ساعات">6 ساعات</option>
                <option value="7 ساعات">7 ساعات</option>
                <option value="8 ساعات">8 ساعات</option>
              </select>
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">الحالة</label>
              <select id="lessonStatusInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 text-sm font-bold">
                <option value="backlog">المتراكم (متأخر)</option>
                <option value="upcoming">في ميعاده</option>
                <option value="completed">اتذاكر / خلص</option>
              </select>
            </div>

            <button type="submit" id="submitLessonBtn" class="w-full py-3 rounded-2xl bg-gradient-to-l from-indigo-600 to-purple-600 hover:opacity-95 text-white font-extrabold text-sm shadow-lg shadow-indigo-600/25 transition flex items-center justify-center gap-2">
              <i data-lucide="plus" class="w-4 h-4"></i>
              <span id="submitLessonLabel">إضافة الدرس</span>
            </button>
          </form>
        </div>

        <div class="lg:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-5">
          <div class="flex flex-wrap items-center justify-between gap-2 pb-4 border-b border-slate-200/80 dark:border-slate-700/50">
            <h2 class="text-lg font-extrabold">المواد ودروسها (اضغط على أي مادة لفتحها)</h2>
            <div class="flex flex-wrap gap-1.5" id="lessonFilters">
              <button data-filter="all" class="lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-blue-600 text-white">الكل</button>
              <button data-filter="backlog" class="lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-slate-200/80 dark:bg-slate-800">المتراكم</button>
              <button data-filter="upcoming" class="lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-slate-200/80 dark:bg-slate-800">في ميعاده</button>
              <button data-filter="completed" class="lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-slate-200/80 dark:bg-slate-800">خلص</button>
            </div>
          </div>
          <div id="lessonsSubjectsContainer" class="space-y-3"></div>
        </div>
      </section>
    </div>
  </div>

  <script>
    const STORAGE_KEY = 'thanaweya_30day_planner_v2';
    const LESSONS_KEY = 'thanaweya_lessons_v2';
    const THEME_KEY = 'thanaweya_theme_v1';

    const SUBJECTS = [
      { name: 'فيزياء', color: '#3b82f6', icon: '⚡' },
      { name: 'كيمياء', color: '#a855f7', icon: '🧪' },
      { name: 'أحياء', color: '#10b981', icon: '🧬' },
      { name: 'رياضيات', color: '#06b6d4', icon: '📐' },
      { name: 'عربي', color: '#f59e0b', icon: '📖' },
      { name: 'إنجليزي', color: '#f43f5e', icon: '🌍' },
    ];

    const WEEKDAYS = ['الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد', 'الاثنين'];

    const BACKLOG_LESSONS = [
      // Physics (13)
      { title: 'Lecture 16 - 02:56', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '3 ساعات', status: 'backlog' },
      { title: 'Lecture 17 - 02:06', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '2 ساعات', status: 'backlog' },
      { title: 'Lecture 18 - 01:13', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 19 - 01:37', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 20 - 02:19', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '2 ساعات', status: 'backlog' },
      { title: 'Lecture 21 - 02:02', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '2 ساعات', status: 'backlog' },
      { title: 'Lecture 21.5 - 01:29', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 22 - 01:25', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 23 - 01:22', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 24 - 00:47', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '45 دقيقة', status: 'backlog' },
      { title: 'Lecture 25 - 02:30', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: '3 ساعات', status: 'backlog' },
      { title: 'Lecture 26 - 01:34', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 27 - 01:32', subject: 'فيزياء', source: 'أونلاين', schedule: 'الأحد 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      // Chemistry (9)
      { title: 'Lecture 11 - 01:39', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: 'ساعة ونصف', status: 'backlog' },
      { title: 'Lecture 1 - 04:00', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '4 ساعات', status: 'backlog' },
      { title: 'Lecture 2 - 03:34', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '4 ساعات', status: 'backlog' },
      { title: 'Lecture 3 - 03:15', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '3 ساعات', status: 'backlog' },
      { title: 'Lecture 4 - 03:35', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '4 ساعات', status: 'backlog' },
      { title: 'Lecture 5 - 04:46', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '5 ساعات', status: 'backlog' },
      { title: 'Chapter Three Workshop - 07:54', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '8 ساعات', status: 'backlog' },
      { title: 'Lecture 6 - 04:04', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '4 ساعات', status: 'backlog' },
      { title: 'Lecture 7 - 03:41', subject: 'كيمياء', source: 'أونلاين', schedule: 'السبت 2:00 م', duration: '4 ساعات', status: 'backlog' },
      // Arabic (6)
      { title: 'Lecture 8', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      { title: 'Lecture 9', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      { title: 'Lecture 10', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      { title: 'Lecture 11', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      { title: 'Lecture 12', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      { title: 'Lecture 13', subject: 'عربي', source: 'سنتر', schedule: 'الأربعاء 2:00 م', duration: '', status: 'backlog' },
      // Biology / Science (10)
      { title: 'Science Lecture 3', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Lecture 4', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Exam', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 2 - Lecture 1', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 2 - Lecture 2', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 2 - Lecture 3', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 2 - Lecture 4', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 2 - Lecture 5', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 3 - Lecture 1', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
      { title: 'Science Set 3 - Lecture 2', subject: 'أحياء', source: 'سنتر', schedule: 'الخميس 1:00 م', duration: '', status: 'backlog' },
    ];

    function buildDefaultPlan() {
      const plan = {};
      for (let d = 1; d <= 30; d++) plan[d] = [];

      const queue = [
        { title: 'فيزياء — Lecture 16 (02:56)', subject: 'فيزياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 02:56 • بسرعة 1.5x ~1:57' },
        { title: 'أحياء — Science Lecture 3', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 11 (01:39)', subject: 'كيمياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:39 • بسرعة 1.5x ~1:06' },
        { title: 'عربي — Lecture 8', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 17 (02:06)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة ونصف', notes: 'أصلية 02:06 • بسرعة 1.5x ~1:24' },
        { title: 'أحياء — Science Lecture 4', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 1 (04:00)', subject: 'كيمياء', type: 'المتراكم', duration: '3 ساعات', notes: 'أصلية 04:00 • بسرعة 1.5x ~2:40' },
        { title: 'عربي — Lecture 9', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 18 (01:13)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:13 • بسرعة 1.5x ~0:49' },
        { title: 'أحياء — Science Exam', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 2 (03:34)', subject: 'كيمياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 03:34 • بسرعة 1.5x ~2:23' },
        { title: 'عربي — Lecture 10', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 19 (01:37)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:37 • بسرعة 1.5x ~1:05' },
        { title: 'أحياء — Set 2 Lecture 1', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 3 (03:15)', subject: 'كيمياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 03:15 • بسرعة 1.5x ~2:10' },
        { title: 'عربي — Lecture 11', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 20 (02:19)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة ونصف', notes: 'أصلية 02:19 • بسرعة 1.5x ~1:33' },
        { title: 'أحياء — Set 2 Lecture 2', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 4 (03:35)', subject: 'كيمياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 03:35 • بسرعة 1.5x ~2:23' },
        { title: 'عربي — Lecture 12', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 21 (02:02)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة ونصف', notes: 'أصلية 02:02 • بسرعة 1.5x ~1:21' },
        { title: 'أحياء — Set 2 Lecture 3', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 5 (04:46)', subject: 'كيمياء', type: 'المتراكم', duration: '3 ساعات', notes: 'أصلية 04:46 • بسرعة 1.5x ~3:11' },
        { title: 'عربي — Lecture 13', subject: 'عربي', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'فيزياء — Lecture 21.5 (01:29)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:29 • بسرعة 1.5x ~1:00' },
        { title: 'أحياء — Set 2 Lecture 4', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Workshop جزء 1 (04:00)', subject: 'كيمياء', type: 'المتراكم', duration: '3 ساعات', notes: 'نصف الورشة بسرعة 1.5x ~2:40' },
        { title: 'فيزياء — Lecture 22 (01:25)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:25 • بسرعة 1.5x ~0:57' },
        { title: 'أحياء — Set 2 Lecture 5', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Workshop جزء 2 (03:54)', subject: 'كيمياء', type: 'المتراكم', duration: '3 ساعات', notes: 'النصف الثاني بسرعة 1.5x ~2:36' },
        { title: 'فيزياء — Lecture 23 (01:22)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:22 • بسرعة 1.5x ~0:55' },
        { title: 'أحياء — Set 3 Lecture 1', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 6 (04:04)', subject: 'كيمياء', type: 'المتراكم', duration: '3 ساعات', notes: 'أصلية 04:04 • بسرعة 1.5x ~2:42' },
        { title: 'فيزياء — Lecture 24 (00:47)', subject: 'فيزياء', type: 'المتراكم', duration: '30 دقيقة', notes: 'أصلية 00:47 • بسرعة 1.5x ~0:31' },
        { title: 'أحياء — Set 3 Lecture 2', subject: 'أحياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'متراكم من الجدول' },
        { title: 'كيمياء — Lecture 7 (03:41)', subject: 'كيمياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 03:41 • بسرعة 1.5x ~2:27' },
        { title: 'فيزياء — Lecture 25 (02:30)', subject: 'فيزياء', type: 'المتراكم', duration: '2 ساعات', notes: 'أصلية 02:30 • بسرعة 1.5x ~1:40' },
        { title: 'فيزياء — Lecture 26 (01:34)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:34 • بسرعة 1.5x ~1:03' },
        { title: 'فيزياء — Lecture 27 (01:32)', subject: 'فيزياء', type: 'المتراكم', duration: 'ساعة واحدة', notes: 'أصلية 01:32 • بسرعة 1.5x ~1:01' },
      ];

      queue.forEach((item, idx) => {
        const day = (idx % 30) + 1;
        plan[day].push({ id: `seed-${idx + 1}`, ...item, completed: false });
      });

      // إضافة مراجعة الدرس الأساسي في أيام الدروس
      for (let d = 1; d <= 30; d++) {
        const wd = WEEKDAYS[(d - 1) % 7];
        if (wd === 'السبت') plan[d].unshift({ id: `live-chem-${d}`, title: 'درس كيمياء (2:00 م) + مراجعة', subject: 'كيمياء', type: 'محاضرة جديدة', duration: 'ساعتان', notes: 'موعد ثابت', completed: false });
        if (wd === 'الأحد') plan[d].unshift({ id: `live-phy-${d}`, title: 'درس فيزياء (2:00 م) + مراجعة', subject: 'فيزياء', type: 'محاضرة جديدة', duration: 'ساعتان', notes: 'موعد ثابت', completed: false });
        if (wd === 'الثلاثاء') plan[d].unshift({ id: `live-eng-${d}`, title: 'درس إنجليزي (1:00 م) + كلمات', subject: 'إنجليزي', type: 'محاضرة جديدة', duration: 'ساعة ونصف', notes: 'موعد ثابت', completed: false });
        if (wd === 'الأربعاء') plan[d].unshift({ id: `live-arb-${d}`, title: 'درس عربي (2:00 م) + نحو', subject: 'عربي', type: 'محاضرة جديدة', duration: 'ساعة ونصف', notes: 'موعد ثابت', completed: false });
        if (wd === 'الخميس') plan[d].unshift({ id: `live-bio-${d}`, title: 'درس أحياء (1:00 م) + حل', subject: 'أحياء', type: 'محاضرة جديدة', duration: 'ساعة ونصف', notes: 'موعد ثابت', completed: false });
      }
      return plan;
    }

    function loadPlan() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) {
          const fresh = buildDefaultPlan();
          localStorage.setItem(STORAGE_KEY, JSON.stringify(fresh));
          return fresh;
        }
        const parsed = JSON.parse(raw);
        for (let d = 1; d <= 30; d++) if (!Array.isArray(parsed[d])) parsed[d] = [];
        return parsed;
      } catch {
        return buildDefaultPlan();
      }
    }

    function savePlan() {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.plan));
    }

    function loadLessons() {
      try {
        const raw = localStorage.getItem(LESSONS_KEY);
        if (!raw) {
          const seeded = BACKLOG_LESSONS.map((l, i) => ({ id: `les-${i + 1}`, ...l }));
          localStorage.setItem(LESSONS_KEY, JSON.stringify(seeded));
          return seeded;
        }
        return JSON.parse(raw);
      } catch {
        return [];
      }
    }

    function saveLessons() {
      localStorage.setItem(LESSONS_KEY, JSON.stringify(state.lessons));
    }

    const state = {
      selectedDay: 1,
      editingTaskId: null,
      editingLessonId: null,
      lessonFilter: 'all',
      openSubjects: { 'فيزياء': true },
      plan: loadPlan(),
      lessons: loadLessons(),
      timer: { mode: 'focus', focusMinutes: 25, breakMinutes: 5, remainingSeconds: 25 * 60, running: false, intervalId: null }
    };

    function showToast(msg) {
      const el = document.getElementById('toast');
      document.getElementById('toastText').textContent = msg;
      el.classList.remove('hidden'); el.classList.add('flex');
      clearTimeout(showToast._t);
      showToast._t = setTimeout(() => { el.classList.add('hidden'); el.classList.remove('flex'); }, 2400);
    }

    function confirmAction(title, message) {
      return new Promise((resolve) => {
        const modal = document.getElementById('confirmModal');
        document.getElementById('confirmTitle').textContent = title;
        document.getElementById('confirmMessage').textContent = message;
        modal.classList.remove('hidden'); modal.classList.add('flex');
        const ok = document.getElementById('confirmOkBtn');
        const cancel = document.getElementById('confirmCancelBtn');
        const cleanup = (res) => { modal.classList.add('hidden'); modal.classList.remove('flex'); ok.onclick = null; cancel.onclick = null; resolve(res); };
        ok.onclick = () => cleanup(true);
        cancel.onclick = () => cleanup(false);
      });
    }

    function applyTheme(isDark) {
      document.documentElement.classList.toggle('dark', isDark);
      document.body.classList.toggle('bg-mesh-dark', isDark);
      document.body.classList.toggle('bg-mesh-light', !isDark);
      document.getElementById('themeIcon').setAttribute('data-lucide', isDark ? 'sun' : 'moon');
      document.getElementById('themeLabel').textContent = isDark ? 'الوضع النهاري' : 'الوضع الليلي';
      localStorage.setItem(THEME_KEY, isDark ? 'dark' : 'light');
      lucide.createIcons();
    }

    function switchMainTab(tab) {
      const isPlanner = tab === 'planner';
      document.getElementById('plannerView').classList.toggle('hidden', !isPlanner);
      document.getElementById('lessonsView').classList.toggle('hidden', isPlanner);
      document.getElementById('navPlannerBtn').className = isPlanner
        ? 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 bg-gradient-to-l from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-600/25'
        : 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 text-slate-600 dark:text-slate-300 hover:bg-slate-200/70 dark:hover:bg-slate-800/70';
      document.getElementById('navLessonsBtn').className = !isPlanner
        ? 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 bg-gradient-to-l from-indigo-600 to-purple-600 text-white shadow-lg shadow-indigo-600/25'
        : 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 text-slate-600 dark:text-slate-300 hover:bg-slate-200/70 dark:hover:bg-slate-800/70';
      if (!isPlanner) renderLessons();
    }

    function renderDashboard() {
      let total = 0, completed = 0;
      const stats = Object.fromEntries(SUBJECTS.map(s => [s.name, { total: 0, done: 0 }]));
      for (let d = 1; d <= 30; d++) {
        for (const t of state.plan[d]) {
          total++;
          if (t.completed) completed++;
          if (stats[t.subject]) { stats[t.subject].total++; if (t.completed) stats[t.subject].done++; }
        }
      }
      const pct = total ? Math.round((completed / total) * 100) : 0;
      document.getElementById('overallPercentText').textContent = `${pct}%`;
      document.getElementById('completedCountText').textContent = `${completed} / ${total}`;
      const ring = document.getElementById('overallRing');
      const circ = 2 * Math.PI * 26;
      ring.style.strokeDashoffset = circ - (pct / 100) * circ;

      let streak = 0;
      for (let d = 1; d <= 30; d++) {
        if (state.plan[d].some(t => t.completed)) streak++;
        else break;
      }
      document.getElementById('streakCountText').textContent = streak;

      document.getElementById('subjectProgressContainer').innerHTML = SUBJECTS.map(s => {
        const st = stats[s.name];
        const sp = st.total ? Math.round((st.done / st.total) * 100) : 0;
        return `<div class="rounded-2xl p-3 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50">
          <div class="flex items-center justify-between text-xs font-extrabold mb-1.5"><span>${s.icon} ${s.name}</span><span>${sp}%</span></div>
          <div class="w-full h-1.5 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
            <div class="h-full rounded-full" style="width:${sp}%;background:${s.color}"></div>
          </div>
        </div>`;
      }).join('');
    }

    function renderDaysGrid() {
      const grid = document.getElementById('daysGrid');
      grid.innerHTML = '';
      for (let d = 1; d <= 30; d++) {
        const tasks = state.plan[d];
        const done = tasks.filter(t => t.completed).length;
        const total = tasks.length;
        let dot = 'bg-slate-400/50';
        if (total > 0 && done === total) dot = 'bg-emerald-500';
        else if (done > 0) dot = 'bg-amber-500';
        const active = d === state.selectedDay ? 'day-pill-active bg-blue-500/10' : 'bg-slate-100/75 dark:bg-slate-900/60 border-slate-200/70 dark:border-slate-700/50';
        const wd = WEEKDAYS[(d - 1) % 7];
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = `day-pill rounded-2xl p-2.5 border text-center flex flex-col items-center gap-1 ${active}`;
        btn.innerHTML = `<span class="text-[10px] font-bold text-slate-400">${wd}</span><span class="text-sm font-black">يوم ${d}</span><span class="flex items-center gap-1 text-[10px] font-bold text-slate-500 dark:text-slate-400"><span class="w-2 h-2 rounded-full ${dot}"></span>${done}/${total}</span>`;
        btn.onclick = () => { state.selectedDay = d; cancelTaskEdit(); renderAll(); };
        grid.appendChild(btn);
      }
    }

    function renderDayTasks() {
      const d = state.selectedDay;
      const tasks = state.plan[d];
      const done = tasks.filter(t => t.completed).length;
      document.getElementById('formDayLabel').textContent = `اليوم ${d}`;
      document.getElementById('selectedDayTitle').textContent = `اليوم ${d} (${WEEKDAYS[(d - 1) % 7]})`;
      document.getElementById('selectedDayBadge').textContent = `${done} / ${tasks.length} مكتمل`;

      const container = document.getElementById('tasksListContainer');
      if (!tasks.length) {
        container.innerHTML = `<div class="text-center py-12 text-slate-400 text-sm font-bold">مفيش مهام في اليوم ده لسه — أضف مهمة من النموذج.</div>`;
        return;
      }

      container.innerHTML = tasks.map(t => {
        const sub = SUBJECTS.find(s => s.name === t.subject) || SUBJECTS[0];
        const badgeColor = t.type === 'المتراكم' ? 'bg-rose-500/15 text-rose-500' : 'bg-blue-500/15 text-blue-500';
        return `<div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-start justify-between gap-3">
          <div class="flex items-start gap-3 min-w-0">
            <input type="checkbox" class="task-check mt-0.5" ${t.completed ? 'checked' : ''} onchange="toggleTask('${t.id}')" />
            <div class="min-w-0">
              <p class="text-sm font-extrabold ${t.completed ? 'line-through text-slate-400' : ''}">${t.title}</p>
              <div class="flex flex-wrap items-center gap-1.5 mt-1.5">
                <span class="text-[11px] font-bold px-2 py-0.5 rounded-lg" style="background:${sub.color}22;color:${sub.color}">${sub.icon} ${t.subject}</span>
                <span class="text-[11px] font-bold px-2 py-0.5 rounded-lg ${badgeColor}">${t.type}</span>
                ${t.duration ? `<span class="text-[11px] font-bold px-2 py-0.5 rounded-lg bg-slate-200/80 dark:bg-slate-800">⏱ ${t.duration}</span>` : ''}
              </div>
              ${t.notes ? `<p class="text-xs text-slate-500 dark:text-slate-400 mt-1.5">${t.notes}</p>` : ''}
            </div>
          </div>
          <div class="flex items-center gap-1 flex-shrink-0">
            <button onclick="editTask('${t.id}')" class="p-2 rounded-xl hover:bg-blue-500/15 text-blue-500 transition" title="تعديل"><i data-lucide="pencil" class="w-4 h-4"></i></button>
            <button onclick="deleteTask('${t.id}')" class="p-2 rounded-xl hover:bg-rose-500/15 text-rose-500 transition" title="حذف"><i data-lucide="trash-2" class="w-4 h-4"></i></button>
          </div>
        </div>`;
      }).join('');
      lucide.createIcons();
    }

    function toggleTask(id) {
      const t = state.plan[state.selectedDay].find(x => x.id === id);
      if (!t) return;
      t.completed = !t.completed;
      savePlan(); renderAll();
    }

    function editTask(id) {
      const t = state.plan[state.selectedDay].find(x => x.id === id);
      if (!t) return;
      state.editingTaskId = id;
      document.getElementById('taskTitleInput').value = t.title;
      document.getElementById('taskSubjectInput').value = t.subject;
      document.getElementById('taskTypeInput').value = t.type;
      document.getElementById('taskDurationInput').value = t.duration || '';
      document.getElementById('taskNotesInput').value = t.notes || '';
      document.getElementById('submitTaskLabel').textContent = 'حفظ التعديلات';
      document.getElementById('cancelEditBtn').classList.remove('hidden');
    }

    function cancelTaskEdit() {
      state.editingTaskId = null;
      document.getElementById('taskForm').reset();
      document.getElementById('taskDurationInput').value = '';
      document.getElementById('submitTaskLabel').textContent = 'إضافة إلى خطة اليوم';
      document.getElementById('cancelEditBtn').classList.add('hidden');
    }

    function deleteTask(id) {
      state.plan[state.selectedDay] = state.plan[state.selectedDay].filter(x => x.id !== id);
      savePlan(); renderAll(); showToast('تم حذف المهمة');
    }

    document.getElementById('taskForm').onsubmit = (e) => {
      e.preventDefault();
      const title = document.getElementById('taskTitleInput').value.trim();
      if (!title) return;
      const h = document.getElementById('taskDurationHoursSelect').value;
      const m = document.getElementById('taskDurationMinutesSelect').value;
      let duration = document.getElementById('taskDurationInput').value;
      if (!duration && (h || m)) duration = [h ? `${h} س` : '', m ? `${m} د` : ''].filter(Boolean).join(' و ');

      const payload = {
        title,
        subject: document.getElementById('taskSubjectInput').value,
        type: document.getElementById('taskTypeInput').value,
        duration,
        notes: document.getElementById('taskNotesInput').value.trim(),
      };

      if (state.editingTaskId) {
        const idx = state.plan[state.selectedDay].findIndex(x => x.id === state.editingTaskId);
        if (idx !== -1) state.plan[state.selectedDay][idx] = { ...state.plan[state.selectedDay][idx], ...payload };
        showToast('تم تحديث المهمة');
      } else {
        state.plan[state.selectedDay].push({ id: `t-${Date.now()}`, ...payload, completed: false });
        showToast('تمت إضافة المهمة');
      }
      cancelTaskEdit(); savePlan(); renderAll();
    };

    document.querySelectorAll('.task-dur-chip').forEach(btn => {
      btn.onclick = () => {
        document.getElementById('taskDurationInput').value = btn.dataset.dur;
        document.querySelectorAll('.task-dur-chip').forEach(b => b.classList.remove('bg-blue-600', 'text-white'));
        btn.classList.add('bg-blue-600', 'text-white');
      };
    });

    // Schedule picker
    let selectedLessonDays = ['السبت'];
    function syncSchedulePreview() {
      const h = document.getElementById('lessonHourInput').value;
      const m = document.getElementById('lessonMinuteInput').value;
      const p = document.getElementById('lessonPeriodInput').value;
      const daysText = selectedLessonDays.length ? selectedLessonDays.join('، ') : 'بدون يوم';
      const val = `${daysText} ${h}:${m} ${p}`;
      document.getElementById('lessonScheduleInput').value = val;
      document.getElementById('lessonSchedulePreview').textContent = val;
    }

    document.querySelectorAll('.lesson-day-chip').forEach(btn => {
      btn.onclick = () => {
        const day = btn.dataset.day;
        if (selectedLessonDays.includes(day)) selectedLessonDays = selectedLessonDays.filter(d => d !== day);
        else selectedLessonDays.push(day);
        document.querySelectorAll('.lesson-day-chip').forEach(b => {
          const active = selectedLessonDays.includes(b.dataset.day);
          b.classList.toggle('bg-indigo-600', active);
          b.classList.toggle('text-white', active);
        });
        syncSchedulePreview();
      };
    });
    ['lessonHourInput', 'lessonMinuteInput', 'lessonPeriodInput'].forEach(id => document.getElementById(id).onchange = syncSchedulePreview);

    function renderLessons() {
      const all = state.lessons;
      const backlog = all.filter(l => l.status === 'backlog').length;
      const done = all.filter(l => l.status === 'completed').length;
      const upcoming = all.filter(l => l.status === 'upcoming').length;

      document.getElementById('lessonTotalCount').textContent = all.length;
      document.getElementById('lessonBacklogCount').textContent = backlog;
      document.getElementById('lessonCompletedCount').textContent = done;
      document.getElementById('lessonUpcomingCount').textContent = upcoming;

      const badge = document.getElementById('navBacklogCount');
      badge.textContent = backlog;
      badge.classList.toggle('hidden', backlog === 0);

      const container = document.getElementById('lessonsSubjectsContainer');
      container.innerHTML = SUBJECTS.map(sub => {
        const items = all.filter(l => l.subject === sub.name && (state.lessonFilter === 'all' || l.status === state.lessonFilter));
        const subBacklog = all.filter(l => l.subject === sub.name && l.status === 'backlog').length;
        const isOpen = !!state.openSubjects[sub.name];

        return `<div class="rounded-2xl border border-slate-200/80 dark:border-slate-700/60 overflow-hidden bg-slate-100/60 dark:bg-slate-900/45">
          <button type="button" onclick="toggleSubjectCard('${sub.name}')" class="w-full p-4 flex items-center justify-between gap-3 text-right hover:bg-slate-200/40 dark:hover:bg-slate-800/40 transition">
            <div class="flex items-center gap-2.5">
              <span class="text-lg">${sub.icon}</span>
              <span class="font-extrabold text-sm sm:text-base">${sub.name}</span>
              <span class="text-xs font-bold px-2.5 py-0.5 rounded-full bg-slate-200 dark:bg-slate-800">${items.length} درس</span>
              ${subBacklog ? `<span class="text-xs font-extrabold px-2.5 py-0.5 rounded-full bg-rose-500/15 text-rose-500">${subBacklog} متراكم</span>` : ''}
            </div>
            <i data-lucide="${isOpen ? 'chevron-up' : 'chevron-down'}" class="w-4 h-4 text-slate-400"></i>
          </button>
          <div class="${isOpen ? 'block' : 'hidden'} p-3 pt-0 space-y-2">
            ${items.length ? items.map(l => {
              const stLabel = l.status === 'backlog' ? 'المتراكم' : l.status === 'completed' ? 'خلص' : 'في ميعاده';
              const stClass = l.status === 'backlog' ? 'bg-rose-500/15 text-rose-500' : l.status === 'completed' ? 'bg-emerald-500/15 text-emerald-500' : 'bg-amber-500/15 text-amber-500';
              return `<div class="rounded-xl p-3 bg-white/80 dark:bg-slate-900/90 border border-slate-200/70 dark:border-slate-800 flex flex-wrap items-center justify-between gap-2">
                <div>
                  <p class="text-xs sm:text-sm font-extrabold">${l.title}</p>
                  <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">${l.schedule || ''} • ${l.source || ''}${l.duration ? ` • ${l.duration}` : ''}</p>
                </div>
                <div class="flex items-center gap-1.5">
                  <button onclick="cycleLessonStatus('${l.id}')" class="text-[11px] font-extrabold px-2.5 py-1 rounded-lg ${stClass}">${stLabel}</button>
                  <button onclick="deleteLesson('${l.id}')" class="p-1.5 rounded-lg text-rose-500 hover:bg-rose-500/15"><i data-lucide="trash-2" class="w-3.5 h-3.5"></i></button>
                </div>
              </div>`;
            }).join('') : `<p class="text-xs text-slate-400 py-2 text-center">لا توجد دروس مطابقة للفلتر.</p>`}
          </div>
        </div>`;
      }).join('');
      lucide.createIcons();
    }

    function toggleSubjectCard(name) {
      state.openSubjects[name] = !state.openSubjects[name];
      renderLessons();
    }

    function cycleLessonStatus(id) {
      const order = ['backlog', 'upcoming', 'completed'];
      const l = state.lessons.find(x => x.id === id);
      if (!l) return;
      l.status = order[(order.indexOf(l.status) + 1) % order.length];
      saveLessons(); renderLessons();
    }

    function deleteLesson(id) {
      state.lessons = state.lessons.filter(x => x.id !== id);
      saveLessons(); renderLessons(); showToast('تم حذف الدرس');
    }

    document.getElementById('lessonForm').onsubmit = (e) => {
      e.preventDefault();
      const title = document.getElementById('lessonTitleInput').value.trim();
      if (!title) return;
      state.lessons.unshift({
        id: `les-${Date.now()}`,
        title,
        subject: document.getElementById('lessonSubjectInput').value,
        source: document.getElementById('lessonSourceInput').value,
        schedule: document.getElementById('lessonScheduleInput').value,
        duration: document.getElementById('lessonDurationInput').value,
        status: document.getElementById('lessonStatusInput').value,
      });
      saveLessons();
      document.getElementById('lessonForm').reset();
      syncSchedulePreview();
      state.openSubjects[document.getElementById('lessonSubjectInput').value] = true;
      renderLessons();
      showToast('تمت إضافة الدرس');
    };

    document.querySelectorAll('.lesson-filter-btn').forEach(btn => {
      btn.onclick = () => {
        state.lessonFilter = btn.dataset.filter;
        document.querySelectorAll('.lesson-filter-btn').forEach(b => b.className = 'lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-slate-200/80 dark:bg-slate-800');
        btn.className = 'lesson-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold bg-blue-600 text-white';
        renderLessons();
      };
    });

    // Pomodoro
    function updateTimerUI() {
      const s = state.timer.remainingSeconds;
      const mm = String(Math.floor(s / 60)).padStart(2, '0');
      const ss = String(s % 60).padStart(2, '0');
      document.getElementById('timerDisplay').textContent = `${mm}:${ss}`;
      const total = (state.timer.mode === 'focus' ? state.timer.focusMinutes : state.timer.breakMinutes) * 60;
      document.getElementById('timerProgressBar').style.width = `${Math.max(0, Math.min(100, (s / total) * 100))}%`;
      document.getElementById('timerStartLabel').textContent = state.timer.running ? 'إيقاف' : 'ابدأ';
      document.getElementById('timerPlayIcon').setAttribute('data-lucide', state.timer.running ? 'pause' : 'play');
      lucide.createIcons();
    }

    function setTimerMode(mode) {
      clearInterval(state.timer.intervalId);
      state.timer.running = false;
      state.timer.mode = mode;
      const mins = mode === 'focus' ? Number(document.getElementById('focusMinutesInput').value || 25) : Number(document.getElementById('breakMinutesInput').value || 5);
      if (mode === 'focus') state.timer.focusMinutes = mins; else state.timer.breakMinutes = mins;
      state.timer.remainingSeconds = mins * 60;
      document.getElementById('pomodoroModeBadge').textContent = mode === 'focus' ? 'مذاكرة' : 'استراحة';
      updateTimerUI();
    }

    document.getElementById('pomoFocusTab').onclick = () => setTimerMode('focus');
    document.getElementById('pomoBreakTab').onclick = () => setTimerMode('break');
    document.getElementById('timerResetBtn').onclick = () => setTimerMode(state.timer.mode);
    document.getElementById('timerStartPauseBtn').onclick = () => {
      if (state.timer.running) {
        clearInterval(state.timer.intervalId);
        state.timer.running = false;
        updateTimerUI();
        return;
      }
      state.timer.running = true;
      updateTimerUI();
      state.timer.intervalId = setInterval(() => {
        if (state.timer.remainingSeconds > 0) {
          state.timer.remainingSeconds--;
          updateTimerUI();
        } else {
          setTimerMode(state.timer.mode === 'focus' ? 'break' : 'focus');
          showToast('انتهى الوقت!');
        }
      }, 1000);
    };

    // Global actions
    document.getElementById('prevDayBtn').onclick = () => { state.selectedDay = Math.max(1, state.selectedDay - 1); renderAll(); };
    document.getElementById('nextDayBtn').onclick = () => { state.selectedDay = Math.min(30, state.selectedDay + 1); renderAll(); };
    document.getElementById('cancelEditBtn').onclick = cancelTaskEdit;
    document.getElementById('themeToggleBtn').onclick = () => applyTheme(!document.documentElement.classList.contains('dark'));

    document.getElementById('reloadBacklogBtn').onclick = async () => {
      const ok = await confirmAction('إعادة تحميل جدول المتراكم', 'هيعيد توزيع الـ 38 محاضرة متراكمة ومواعيد دروسك على الـ 30 يوم.');
      if (!ok) return;
      state.plan = buildDefaultPlan();
      state.lessons = BACKLOG_LESSONS.map((l, i) => ({ id: `les-${i + 1}`, ...l }));
      savePlan(); saveLessons(); renderAll(); showToast('تم تحميل جدول المتراكم');
    };

    document.getElementById('resetAllBtn').onclick = async () => {
      const ok = await confirmAction('مسح الكل', 'هيمسح كل البيانات المحفوظة محليًا من المتصفح.');
      if (!ok) return;
      localStorage.removeItem(STORAGE_KEY);
      localStorage.removeItem(LESSONS_KEY);
      state.plan = buildDefaultPlan();
      state.lessons = BACKLOG_LESSONS.map((l, i) => ({ id: `les-${i + 1}`, ...l }));
      renderAll(); showToast('تمت إعادة الضبط');
    };

    function renderAll() {
      renderDashboard();
      renderDaysGrid();
      renderDayTasks();
      renderLessons();
    }

    applyTheme(localStorage.getItem(THEME_KEY) !== 'light');
    syncSchedulePreview();
    renderAll();
    updateTimerUI();
  </script>
</body>
</html>
