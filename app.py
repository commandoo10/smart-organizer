from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="منظّم مذاكرة تالتة ثانوي",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# إزالة هوامش Streamlit الافتراضية ليكون العرض أقرب للتطبيق الكامل
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            padding-left: 0.5rem;
            padding-right: 0.5rem;
            max-width: 100%;
        }
        iframe {
            width: 100%;
            border: none;
            border-radius: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = Path(__file__).resolve().parent
CANDIDATES = [
    BASE_DIR / "study_planner_30_days.html",
    BASE_DIR / "index.html",
    BASE_DIR / "planner.html",
]

html_path = next((p for p in CANDIDATES if p.exists()), None)

if html_path is None:
    st.error("ملف HTML مش موجود جنب app.py. ارفع `study_planner_30_days.html` في نفس مجلد `app.py`.")
    st.stop()

html_code = html_path.read_text(encoding="utf-8")
components.html(html_code, height=1150, scrolling=True)
<!DOCTYPE html>
<html lang="ar" dir="rtl" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>منظّم مذاكرة تالتة ثانوي — خطة 30 يوم</title>

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Google Fonts: Cairo & Tajawal -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet" />

  <!-- Lucide Icons -->
  <script src="https://unpkg.com/lucide@latest"></script>

  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            cairo: ['Cairo', 'Tajawal', 'sans-serif'],
          },
          colors: {
            physics: '#3b82f6',
            chemistry: '#a855f7',
            biology: '#10b981',
            math: '#06b6d4',
            arabic: '#f59e0b',
            english: '#f43f5e',
          },
          boxShadow: {
            glow: '0 0 25px rgba(59, 130, 246, 0.25)',
          }
        }
      }
    };
  </script>

  <style>
    * {
      box-sizing: border-box;
    }

    body {
      font-family: 'Cairo', 'Tajawal', sans-serif;
      transition: background-color 0.35s ease, color 0.35s ease;
      overflow-x: hidden;
    }

    /* Animated subtle background mesh */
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

    /* Glassmorphism cards */
    .glass-card {
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      transition: transform 0.2s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }

    .dark .glass-card {
      background: rgba(15, 23, 42, 0.65);
      border: 1px solid rgba(148, 163, 184, 0.14);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }

    html:not(.dark) .glass-card {
      background: rgba(255, 255, 255, 0.78);
      border: 1px solid rgba(148, 163, 184, 0.28);
      box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
      width: 7px;
      height: 7px;
    }
    ::-webkit-scrollbar-track {
      background: transparent;
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(148, 163, 184, 0.35);
      border-radius: 999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(148, 163, 184, 0.55);
    }

    /* Smooth animations */
    @keyframes fadeInUp {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .animate-in {
      animation: fadeInUp 0.28s ease-out forwards;
    }

    /* Custom Checkbox */
    .task-check {
      appearance: none;
      -webkit-appearance: none;
      width: 22px;
      height: 22px;
      border-radius: 7px;
      border: 2px solid rgba(148, 163, 184, 0.5);
      display: grid;
      place-content: center;
      cursor: pointer;
      transition: all 0.2s ease;
      flex-shrink: 0;
    }
    .task-check:checked {
      background-color: #10b981;
      border-color: #10b981;
    }
    .task-check:checked::after {
      content: '✓';
      color: #ffffff;
      font-size: 13px;
      font-weight: 800;
      line-height: 1;
    }

    .day-pill {
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .day-pill:hover {
      transform: translateY(-2px);
    }
    .day-pill-active {
      border-color: #3b82f6 !important;
      box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.35), 0 8px 20px rgba(59, 130, 246, 0.22);
    }

    .progress-bar-fill {
      transition: width 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .modal-backdrop {
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
    }
  </style>
</head>

<body class="bg-mesh-dark text-slate-900 dark:text-slate-100 min-h-screen">

  <!-- Toast Notification -->
  <div id="toast" class="fixed bottom-5 left-1/2 -translate-x-1/2 z-50 hidden px-5 py-3 rounded-2xl glass-card text-sm font-bold shadow-2xl flex items-center gap-2 border border-emerald-500/40 text-emerald-600 dark:text-emerald-300">
    <i data-lucide="check-circle-2" class="w-4 h-4"></i>
    <span id="toastText">تم الحفظ بنجاح</span>
  </div>

  <!-- Confirmation Modal (No native alert/confirm) -->
  <div id="confirmModal" class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-950/60 modal-backdrop">
    <div class="glass-card rounded-3xl w-full max-w-md p-6 animate-in">
      <div class="flex items-center gap-3 mb-3">
        <div class="w-11 h-11 rounded-2xl bg-rose-500/15 text-rose-500 flex items-center justify-center">
          <i data-lucide="alert-triangle" class="w-6 h-6"></i>
        </div>
        <h3 id="confirmTitle" class="text-lg font-extrabold">تأكيد الإجراء</h3>
      </div>
      <p id="confirmMessage" class="text-sm text-slate-600 dark:text-slate-300 leading-relaxed mb-6">
        هل أنت متأكد؟
      </p>
      <div class="flex items-center gap-3 justify-end">
        <button id="confirmCancelBtn" class="px-4 py-2.5 rounded-xl text-sm font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition">
          إلغاء
        </button>
        <button id="confirmOkBtn" class="px-5 py-2.5 rounded-xl text-sm font-bold bg-rose-600 hover:bg-rose-700 text-white shadow-lg shadow-rose-600/25 transition">
          تأكيد
        </button>
      </div>
    </div>
  </div>

  <!-- Main Container -->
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

    <!-- Main Navigation Tabs -->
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

    <!-- Planner View Wrapper (Kept 100% intact) -->
    <div id="plannerView" class="space-y-6">
    <!-- Top Dashboard Stats + Pomodoro -->
    <section class="grid grid-cols-1 xl:grid-cols-12 gap-5">

      <!-- Dashboard Overview (8 cols) -->
      <div class="xl:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-6">
        <!-- Quick Metrics -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <!-- Overall Progress -->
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
              <div class="absolute inset-0 flex items-center justify-center">
                <i data-lucide="trending-up" class="w-5 h-5 text-blue-500"></i>
              </div>
            </div>
          </div>

          <!-- Completed Tasks -->
          <div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-center justify-between gap-3">
            <div>
              <p class="text-xs font-bold text-slate-500 dark:text-slate-400">المهام المكتملة</p>
              <p id="completedCountText" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">0 / 0</p>
              <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">مهمة ومحاضرة</p>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-emerald-500/15 text-emerald-500 flex items-center justify-center flex-shrink-0">
              <i data-lucide="check-check" class="w-6 h-6"></i>
            </div>
          </div>

          <!-- Study Streak -->
          <div class="rounded-2xl p-4 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-700/50 flex items-center justify-between gap-3">
            <div>
              <p class="text-xs font-bold text-slate-500 dark:text-slate-400">سلسلة الالتزام</p>
              <p class="text-2xl sm:text-3xl font-black text-amber-500 mt-1">
                <span id="streakCountText">0</span> <span class="text-sm font-bold">يوم</span>
              </p>
              <p class="text-[11px] text-slate-500 dark:text-slate-400 mt-0.5">أيام متتالية بإنجاز</p>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-amber-500/15 text-amber-500 flex items-center justify-center flex-shrink-0">
              <i data-lucide="flame" class="w-6 h-6"></i>
            </div>
          </div>
        </div>

        <!-- Subject Progress Bars -->
        <div>
          <div class="flex items-center justify-between mb-3">
            <h2 class="text-sm font-extrabold flex items-center gap-2">
              <i data-lucide="bar-chart-3" class="w-4 h-4 text-indigo-500"></i>
              <span>تقدّم المواد الدراسية</span>
            </h2>
            <span class="text-[11px] text-slate-500 dark:text-slate-400 font-semibold">يُحدَّث تلقائيًا مع كل مهمة</span>
          </div>
          <div id="subjectProgressContainer" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-3">
            <!-- Rendered by JS -->
          </div>
        </div>
      </div>

      <!-- Pomodoro Focus Timer (4 cols) -->
      <div class="xl:col-span-4 glass-card rounded-3xl p-5 sm:p-6 flex flex-col justify-between">
        <div class="flex items-center justify-between mb-3">
          <div class="flex items-center gap-2">
            <div class="w-8 h-8 rounded-xl bg-rose-500/15 text-rose-500 flex items-center justify-center">
              <i data-lucide="timer" class="w-4 h-4"></i>
            </div>
            <h2 class="text-sm sm:text-base font-extrabold">مؤقت التركيز (بومودورو)</h2>
          </div>
          <span id="pomodoroModeBadge" class="text-[11px] font-bold px-2.5 py-1 rounded-full bg-blue-500/15 text-blue-600 dark:text-blue-400">
            مذاكرة
          </span>
        </div>

        <!-- Mode Selector -->
        <div class="grid grid-cols-2 gap-2 p-1 rounded-2xl bg-slate-200/70 dark:bg-slate-900/70 mb-4">
          <button id="pomoFocusTab" class="py-1.5 rounded-xl text-xs font-extrabold transition bg-white dark:bg-slate-800 shadow-sm text-blue-600 dark:text-blue-400">
            جلسة تركيز
          </button>
          <button id="pomoBreakTab" class="py-1.5 rounded-xl text-xs font-extrabold transition text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white">
            استراحة قصيرة
          </button>
        </div>

        <!-- Timer Display -->
        <div class="flex flex-col items-center justify-center my-2">
          <div id="timerDisplay" class="text-5xl sm:text-6xl font-black tracking-wider tabular-nums text-slate-800 dark:text-white drop-shadow-sm">
            25:00
          </div>
          <div class="w-full h-2 rounded-full bg-slate-200 dark:bg-slate-800 mt-4 overflow-hidden">
            <div id="timerProgressBar" class="h-full bg-gradient-to-l from-blue-500 to-indigo-500 rounded-full transition-all duration-500" style="width: 100%"></div>
          </div>
        </div>

        <!-- Custom Minutes Inputs -->
        <div class="grid grid-cols-2 gap-2.5 my-4">
          <label class="flex items-center justify-between gap-2 px-3 py-1.5 rounded-xl bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50 text-[11px] font-bold">
            <span class="text-slate-500 dark:text-slate-400">تركيز (د)</span>
            <input id="focusMinutesInput" type="number" min="1" max="120" value="25" class="w-12 bg-transparent text-center font-black focus:outline-none text-slate-800 dark:text-white" />
          </label>
          <label class="flex items-center justify-between gap-2 px-3 py-1.5 rounded-xl bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50 text-[11px] font-bold">
            <span class="text-slate-500 dark:text-slate-400">راحة (د)</span>
            <input id="breakMinutesInput" type="number" min="1" max="60" value="5" class="w-12 bg-transparent text-center font-black focus:outline-none text-slate-800 dark:text-white" />
          </label>
        </div>

        <!-- Timer Controls -->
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

    <!-- 30-Day Interactive Calendar Grid -->
    <section class="glass-card rounded-3xl p-5 sm:p-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-4">
        <div>
          <h2 class="text-base sm:text-lg font-extrabold flex items-center gap-2">
            <i data-lucide="calendar-days" class="w-5 h-5 text-blue-500"></i>
            <span>خريطة الـ 30 يوم</span>
          </h2>
          <p class="text-xs text-slate-500 dark:text-slate-400 mt-0.5">اضغط على أي يوم لفتح خطته التفصيلية وإضافة أو تعديل المهام</p>
        </div>
        <div class="flex items-center gap-3 text-[11px] font-bold text-slate-500 dark:text-slate-400">
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-emerald-500 inline-block"></span> مكتمل</span>
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-amber-500 inline-block"></span> جاري</span>
          <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-full bg-slate-400/50 inline-block"></span> فارغ</span>
        </div>
      </div>

      <div id="daysGrid" class="grid grid-cols-3 sm:grid-cols-5 md:grid-cols-6 lg:grid-cols-10 gap-2.5">
        <!-- 30 Days Rendered by JS -->
      </div>
    </section>

    <!-- Selected Day Workspace -->
    <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">

      <!-- Add / Edit Task Form (4 cols) -->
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
              class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 focus:outline-none text-sm font-medium transition" />
          </div>

          <div class="grid grid-cols-2 gap-3">
            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المادة</label>
              <select id="taskSubjectInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-bold">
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
              <select id="taskTypeInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-bold">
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
                <select id="taskDurationHoursSelect" class="px-2.5 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold focus:outline-none focus:border-blue-500">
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
                <select id="taskDurationMinutesSelect" class="px-2.5 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold focus:outline-none focus:border-blue-500">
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
              class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 focus:outline-none text-sm font-medium resize-none transition"></textarea>
          </div>

          <button id="submitTaskBtn" type="submit" class="w-full py-3 rounded-2xl bg-gradient-to-l from-blue-600 via-indigo-600 to-purple-600 hover:opacity-95 text-white font-extrabold text-sm shadow-lg shadow-blue-600/25 transition flex items-center justify-center gap-2">
            <i data-lucide="plus" class="w-4 h-4"></i>
            <span id="submitTaskLabel">إضافة إلى خطة اليوم</span>
          </button>
        </form>
      </div>

      <!-- Day Tasks List & Filters (8 cols) -->
      <div class="lg:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-5">
        <!-- Day Header -->
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 border-b border-slate-200/80 dark:border-slate-700/50">
          <div>
            <div class="flex flex-wrap items-center gap-2.5">
              <h2 id="selectedDayTitle" class="text-xl sm:text-2xl font-black">اليوم 1</h2>
              <span id="selectedDayBadge" class="text-xs font-bold px-3 py-1 rounded-full bg-blue-500/15 text-blue-600 dark:text-blue-400">
                0 / 0 مكتمل
              </span>
            </div>
            <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">ركّز على إنهاء مهام اليوم قبل الانتقال لليوم التالي</p>
          </div>

          <div class="flex items-center gap-2">
            <button id="prevDayBtn" title="اليوم السابق" class="p-2.5 rounded-xl bg-slate-200/70 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition">
              <i data-lucide="chevron-right" class="w-4 h-4"></i>
            </button>
            <button id="nextDayBtn" title="اليوم التالي" class="p-2.5 rounded-xl bg-slate-200/70 dark:bg-slate-800 hover:bg-slate-300 dark:hover:bg-slate-700 transition">
              <i data-lucide="chevron-left" class="w-4 h-4"></i>
            </button>
          </div>
        </div>

        <!-- Tasks List -->
        <div id="tasksListContainer" class="space-y-3 min-h-[200px]">
          <!-- Rendered by JS -->
        </div>
      </div>

    </section>
    </div>
    <!-- End Planner View Wrapper -->

    <!-- New Section: Lessons & Schedules (دروسي ومواعيدها) -->
    <div id="lessonsView" class="hidden space-y-6 animate-in">
      <!-- Lessons Quick Summary Bar -->
      <section class="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div>
            <p class="text-xs font-bold text-slate-500 dark:text-slate-400">إجمالي الدروس</p>
            <p id="lessonTotalCount" class="text-2xl sm:text-3xl font-black text-blue-600 dark:text-blue-400 mt-1">0</p>
          </div>
          <div class="w-11 h-11 rounded-2xl bg-blue-500/15 text-blue-500 flex items-center justify-center flex-shrink-0">
            <i data-lucide="layers" class="w-6 h-6"></i>
          </div>
        </div>

        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3 border border-rose-500/25">
          <div>
            <p class="text-xs font-bold text-rose-500">المتراكم (متأخر)</p>
            <p id="lessonBacklogCount" class="text-2xl sm:text-3xl font-black text-rose-600 dark:text-rose-400 mt-1">0</p>
          </div>
          <div class="w-11 h-11 rounded-2xl bg-rose-500/15 text-rose-500 flex items-center justify-center flex-shrink-0">
            <i data-lucide="alert-circle" class="w-6 h-6"></i>
          </div>
        </div>

        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div>
            <p class="text-xs font-bold text-emerald-600 dark:text-emerald-400">اتذاكر / خلص</p>
            <p id="lessonCompletedCount" class="text-2xl sm:text-3xl font-black text-emerald-600 dark:text-emerald-400 mt-1">0</p>
          </div>
          <div class="w-11 h-11 rounded-2xl bg-emerald-500/15 text-emerald-500 flex items-center justify-center flex-shrink-0">
            <i data-lucide="check-circle-2" class="w-6 h-6"></i>
          </div>
        </div>

        <div class="glass-card rounded-3xl p-4 sm:p-5 flex items-center justify-between gap-3">
          <div>
            <p class="text-xs font-bold text-amber-600 dark:text-amber-400">في ميعاده</p>
            <p id="lessonUpcomingCount" class="text-2xl sm:text-3xl font-black text-amber-500 mt-1">0</p>
          </div>
          <div class="w-11 h-11 rounded-2xl bg-amber-500/15 text-amber-500 flex items-center justify-center flex-shrink-0">
            <i data-lucide="clock" class="w-6 h-6"></i>
          </div>
        </div>
      </section>

      <!-- Lessons Workspace -->
      <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-start">
        <!-- Add / Edit Lesson Form (4 cols) -->
        <div class="lg:col-span-4 glass-card rounded-3xl p-5 sm:p-6 lg:sticky lg:top-5">
          <div class="flex items-center justify-between mb-4">
            <h3 class="text-base font-extrabold flex items-center gap-2">
              <i data-lucide="calendar-plus" class="w-5 h-5 text-indigo-500"></i>
              <span id="lessonFormHeading">إضافة درس جديد</span>
            </h3>
            <button id="cancelLessonEditBtn" class="hidden text-xs font-bold text-rose-500 hover:underline">إلغاء التعديل</button>
          </div>

          <form id="lessonForm" class="space-y-3.5">
            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">اسم الدرس / المحاضرة *</label>
              <input id="lessonTitleInput" type="text" required placeholder="مثال: الحث الكهرومغناطيسي - حصة 3"
                class="w-full px-3.5 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 focus:outline-none text-sm font-medium transition" />
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المادة</label>
                <select id="lessonSubjectInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-bold">
                  <option value="فيزياء">⚡ فيزياء</option>
                  <option value="كيمياء">🧪 كيمياء</option>
                  <option value="أحياء">🧬 أحياء</option>
                  <option value="رياضيات">📐 رياضيات</option>
                  <option value="عربي">📖 عربي</option>
                  <option value="إنجليزي">🌍 إنجليزي</option>
                </select>
              </div>
              <div>
                <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">نوع الدرس</label>
                <select id="lessonModeInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-bold">
                  <option value="سنتر">🏫 سنتر</option>
                  <option value="أونلاين">💻 أونلاين</option>
                </select>
              </div>
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">موعد الدرس الأصلي (اليوم + الساعة) *</label>
              <div class="space-y-2.5 p-3 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70">
                <div class="grid grid-cols-4 sm:grid-cols-7 gap-1.5">
                  <button type="button" data-day="السبت" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">السبت</button>
                  <button type="button" data-day="الأحد" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الأحد</button>
                  <button type="button" data-day="الإثنين" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الإثنين</button>
                  <button type="button" data-day="الثلاثاء" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الثلاثاء</button>
                  <button type="button" data-day="الأربعاء" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الأربعاء</button>
                  <button type="button" data-day="الخميس" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الخميس</button>
                  <button type="button" data-day="الجمعة" class="lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition">الجمعة</button>
                </div>
                <div class="grid grid-cols-3 gap-2">
                  <select id="lessonHourInput" class="px-2 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold text-center focus:outline-none focus:border-blue-500">
                    <option value="1">1</option><option value="2">2</option><option value="3">3</option>
                    <option value="4" selected>4</option><option value="5">5</option><option value="6">6</option>
                    <option value="7">7</option><option value="8">8</option><option value="9">9</option>
                    <option value="10">10</option><option value="11">11</option><option value="12">12</option>
                  </select>
                  <select id="lessonMinuteInput" class="px-2 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold text-center focus:outline-none focus:border-blue-500">
                    <option value="00" selected>00</option>
                    <option value="15">15</option>
                    <option value="30">30</option>
                    <option value="45">45</option>
                  </select>
                  <select id="lessonPeriodInput" class="px-2 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold text-center focus:outline-none focus:border-blue-500">
                    <option value="ص">ص</option>
                    <option value="م" selected>م</option>
                  </select>
                </div>
                <p id="lessonSchedulePreview" class="text-[11px] font-bold text-indigo-600 dark:text-indigo-400">
                  اختر يومًا واحدًا أو أكثر لعرض الموعد
                </p>
              </div>
              <input id="lessonScheduleInput" type="hidden" value="" />
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">المدة الأصلية للدرس (اختياري)</label>
              <div class="space-y-2 p-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70">
                <select id="lessonDurationSelect" class="w-full px-3 py-2 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-xs font-extrabold focus:outline-none focus:border-blue-500">
                  <option value="">غير محددة</option>
                  <option value="30 دقيقة">30 دقيقة</option>
                  <option value="45 دقيقة">45 دقيقة</option>
                  <option value="ساعة واحدة">ساعة واحدة</option>
                  <option value="ساعة ونصف">ساعة ونصف</option>
                  <option value="ساعتان">ساعتان</option>
                  <option value="ساعتان ونصف">ساعتان ونصف</option>
                  <option value="3 ساعات">3 ساعات</option>
                  <option value="4 ساعات">4 ساعات</option>
                  <option value="5 ساعات">5 ساعات</option>
                  <option value="6 ساعات">6 ساعات</option>
                  <option value="7 ساعات">7 ساعات</option>
                  <option value="8 ساعات">8 ساعات</option>
                </select>
                <div class="flex flex-wrap gap-1.5">
                  <button type="button" data-ldur="30 دقيقة" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">30 د</button>
                  <button type="button" data-ldur="45 دقيقة" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">45 د</button>
                  <button type="button" data-ldur="ساعة واحدة" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">1 س</button>
                  <button type="button" data-ldur="ساعة ونصف" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">1.5 س</button>
                  <button type="button" data-ldur="ساعتان" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">2 س</button>
                  <button type="button" data-ldur="3 ساعات" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">3 س</button>
                  <button type="button" data-ldur="4 ساعات" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">4 س</button>
                  <button type="button" data-ldur="5 ساعات" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">5 س</button>
                  <button type="button" data-ldur="6 ساعات" class="lesson-dur-chip px-2.5 py-1 rounded-lg text-[11px] font-bold bg-slate-200/80 dark:bg-slate-800 hover:bg-indigo-500/20 hover:text-indigo-500 transition">6 س</button>
                </div>
                <input id="lessonDurationInput" type="hidden" value="" />
              </div>
            </div>

            <div>
              <label class="block text-xs font-bold mb-1.5 text-slate-600 dark:text-slate-300">حالة الدرس</label>
              <select id="lessonStatusInput" class="w-full px-3 py-2.5 rounded-2xl bg-slate-100/90 dark:bg-slate-900/70 border border-slate-200 dark:border-slate-700/70 focus:border-blue-500 focus:outline-none text-sm font-bold">
                <option value="upcoming">⏳ في ميعاده</option>
                <option value="backlog">🚨 متراكم</option>
                <option value="completed">✅ اتذاكر / خلص</option>
              </select>
            </div>

            <button id="submitLessonBtn" type="submit" class="w-full py-3 rounded-2xl bg-gradient-to-l from-indigo-600 via-blue-600 to-purple-600 hover:opacity-95 text-white font-extrabold text-sm shadow-lg shadow-indigo-600/25 transition flex items-center justify-center gap-2">
              <i data-lucide="plus" class="w-4 h-4"></i>
              <span id="submitLessonLabel">إضافة الدرس</span>
            </button>
          </form>
        </div>

        <!-- Lessons List & Filters (8 cols) -->
        <div class="lg:col-span-8 glass-card rounded-3xl p-5 sm:p-6 space-y-5">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-4 border-b border-slate-200/80 dark:border-slate-700/50">
            <div>
              <h2 class="text-xl font-black flex items-center gap-2">
                <i data-lucide="book-open-check" class="w-5 h-5 text-indigo-500"></i>
                <span>جدول دروسي ومواعيدها</span>
              </h2>
              <p class="text-xs text-slate-500 dark:text-slate-400 mt-0.5">تابع مواعيد دروسك الأصلية وميّز المتراكم بوضوح بضغطة واحدة</p>
            </div>
          </div>

          <!-- Lessons Filters -->
          <div class="space-y-3">
            <!-- Status Filter -->
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-xs font-bold text-slate-500 dark:text-slate-400 ml-1">الحالة:</span>
              <button data-lstatus="all" class="lesson-status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-blue-600 text-white shadow-sm">
                الكل
              </button>
              <button data-lstatus="backlog" class="lesson-status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-rose-500/15 hover:text-rose-500">
                المتراكم بس
              </button>
              <button data-lstatus="completed" class="lesson-status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-emerald-500/15 hover:text-emerald-500">
                خلص
              </button>
              <button data-lstatus="upcoming" class="lesson-status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-amber-500/15 hover:text-amber-500">
                في ميعاده
              </button>
            </div>

            <!-- Subject Filter -->
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-xs font-bold text-slate-500 dark:text-slate-400 ml-1">المادة:</span>
              <button data-lsubject="all" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-indigo-600 text-white shadow-sm">
                الكل
              </button>
              <button data-lsubject="فيزياء" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                ⚡ فيزياء
              </button>
              <button data-lsubject="كيمياء" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                🧪 كيمياء
              </button>
              <button data-lsubject="أحياء" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                🧬 أحياء
              </button>
              <button data-lsubject="رياضيات" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                📐 رياضيات
              </button>
              <button data-lsubject="عربي" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                📖 عربي
              </button>
              <button data-lsubject="إنجليزي" class="lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                🌍 إنجليزي
              </button>
            </div>
          </div>

          <!-- Lessons Container -->
          <div id="lessonsListContainer" class="space-y-3 min-h-[200px]">
            <!-- Rendered by JS -->
          </div>
        </div>
      </section>
    </div>

    <footer class="text-center text-xs text-slate-500 dark:text-slate-400 py-4 font-semibold">
      بالتوفيق يا بطل تالتة ثانوي — كل خطوة صغيرة بتفرق ✨ • يتم حفظ تقدمك تلقائيًا على جهازك
    </footer>
  </div>

  <script>
    /*************************************************************************
     * 1. Configuration & Subject Metadata
     *************************************************************************/
    const STORAGE_KEY = 'thanawiya_30day_planner_v1';
    const LESSONS_KEY = 'thanawiya_lessons_v1';
    const THEME_KEY = 'thanawiya_theme_v1';
    const TOTAL_DAYS = 30;

    const SUBJECTS = [
      { name: 'فيزياء', color: '#3b82f6', badge: 'bg-blue-500/15 text-blue-600 dark:text-blue-400 border-blue-500/25', bar: 'bg-blue-500', icon: '⚡' },
      { name: 'كيمياء', color: '#a855f7', badge: 'bg-purple-500/15 text-purple-600 dark:text-purple-400 border-purple-500/25', bar: 'bg-purple-500', icon: '🧪' },
      { name: 'أحياء',  color: '#10b981', badge: 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border-emerald-500/25', bar: 'bg-emerald-500', icon: '🧬' },
      { name: 'رياضيات',color: '#06b6d4', badge: 'bg-cyan-500/15 text-cyan-600 dark:text-cyan-400 border-cyan-500/25', bar: 'bg-cyan-500', icon: '📐' },
      { name: 'عربي',   color: '#f59e0b', badge: 'bg-amber-500/15 text-amber-600 dark:text-amber-400 border-amber-500/25', bar: 'bg-amber-500', icon: '📖' },
      { name: 'إنجليزي',color: '#f43f5e', badge: 'bg-rose-500/15 text-rose-600 dark:text-rose-400 border-rose-500/25', bar: 'bg-rose-500', icon: '🌍' }
    ];

    const SUBJECT_MAP = Object.fromEntries(SUBJECTS.map(s => [s.name, s]));

    const TYPE_BADGES = {
      'محاضرة جديدة': 'bg-indigo-500/15 text-indigo-600 dark:text-indigo-300',
      'مراجعة':       'bg-cyan-500/15 text-cyan-700 dark:text-cyan-300',
      'حل واجب':      'bg-orange-500/15 text-orange-600 dark:text-orange-300',
      'المتراكم':     'bg-pink-500/15 text-pink-600 dark:text-pink-300'
    };

    const LESSON_STATUS_META = {
      backlog:   { label: 'متراكم',        icon: '🚨', cls: 'bg-rose-500/15 text-rose-600 dark:text-rose-400 border-rose-500/30', cardBorder: 'border-rose-500/35 bg-rose-500/5' },
      completed: { label: 'اتذاكر / خلص', icon: '✅', cls: 'bg-emerald-500/15 text-emerald-600 dark:text-emerald-400 border-emerald-500/30', cardBorder: 'border-emerald-500/30 bg-emerald-500/5 opacity-85' },
      upcoming:  { label: 'في ميعاده',     icon: '⏳', cls: 'bg-amber-500/15 text-amber-600 dark:text-amber-400 border-amber-500/30', cardBorder: 'border-slate-200/80 dark:border-slate-700/50 bg-slate-100/70 dark:bg-slate-900/55' }
    };

    /*************************************************************************
     * 2. Pre-populated Balanced Sample Plan (Days 1–5)
     *************************************************************************/
    function createSamplePlan() {
      const uid = (p) => `${p}-${Math.random().toString(36).slice(2, 8)}`;
      const plan = {};
      for (let d = 1; d <= TOTAL_DAYS; d++) plan[d] = [];

      plan[1] = [
        { id: uid('t'), title: 'محاضرة التيار الكهربي وقانون أوم', subject: 'فيزياء', type: 'محاضرة جديدة', duration: '90 دقيقة', notes: 'تركيز على المسائل والرسوم البيانية', completed: true },
        { id: uid('t'), title: 'حل تدريبات النحو — الوحدة الأولى', subject: 'عربي', type: 'حل واجب', duration: '45 دقيقة', notes: 'الهمزات وألف الوصل', completed: true },
        { id: uid('t'), title: 'حفظ كلمات Unit 1 + جمل عليها', subject: 'إنجليزي', type: 'مراجعة', duration: '40 دقيقة', notes: 'تطبيق عملي على 20 كلمة أساسية', completed: false }
      ];
      plan[2] = [
        { id: uid('t'), title: 'العناصر الانتقالية — الخواص العامة', subject: 'كيمياء', type: 'محاضرة جديدة', duration: '80 دقيقة', notes: 'تدوين ملاحظات حالات التأكسد', completed: true },
        { id: uid('t'), title: 'مراجعة الدعامة في النبات', subject: 'أحياء', type: 'مراجعة', duration: '50 دقيقة', notes: 'الفسيولوجية والتركيبية', completed: false },
        { id: uid('t'), title: 'حل 25 سؤال على قانون أوم', subject: 'فيزياء', type: 'حل واجب', duration: '60 دقيقة', notes: 'كتاب الامتحان ص 15–22', completed: false }
      ];
      plan[3] = [
        { id: uid('t'), title: 'الدعامة في الإنسان (الهيكل المحوري)', subject: 'أحياء', type: 'محاضرة جديدة', duration: '75 دقيقة', notes: 'العمود الفقري والجمجمة', completed: false },
        { id: uid('t'), title: 'شرح Grammar Unit 1 (Past Simple & Continuous)', subject: 'إنجليزي', type: 'محاضرة جديدة', duration: '60 دقيقة', notes: 'حل تمارين القواعد مباشرة', completed: false },
        { id: uid('t'), title: 'بلاغة: مراجعة التجربة الشعرية', subject: 'عربي', type: 'مراجعة', duration: '45 دقيقة', notes: 'الصدق الفني والوجدان والفكر', completed: false }
      ];
      plan[4] = [
        { id: uid('t'), title: 'امتحان تراكمي على العناصر الانتقالية', subject: 'كيمياء', type: 'المتراكم', duration: '50 دقيقة', notes: 'بدون فتح الملزمة', completed: false },
        { id: uid('t'), title: 'توصيل المقاومات على التوالي والتوازي', subject: 'فيزياء', type: 'محاضرة جديدة', duration: '95 دقيقة', notes: 'أفكار المقاومة المكافئة', completed: false }
      ];
      plan[5] = [
        { id: uid('t'), title: 'حل امتحان شامل عربي (قراءة + نحو)', subject: 'عربي', type: 'المتراكم', duration: '60 دقيقة', notes: 'تدريب على الوقت', completed: false },
        { id: uid('t'), title: 'مراجعة شاملة على Unit 1', subject: 'إنجليزي', type: 'مراجعة', duration: '45 دقيقة', notes: 'ترجمة + قطعة فهم', completed: false },
        { id: uid('t'), title: 'حل واجب الدعامة في الإنسان', subject: 'أحياء', type: 'حل واجب', duration: '50 دقيقة', notes: 'مراجعة الأخطاء مع الشرح', completed: false }
      ];

      return plan;
    }

    function createSampleLessons() {
      return [
        { id: 'l-1', subject: 'فيزياء', title: 'قانون أوم للدائرة المغلقة', schedule: 'الأحد والأربعاء 4:00 م', mode: 'سنتر', status: 'backlog' },
        { id: 'l-2', subject: 'كيمياء', title: 'العناصر الانتقالية - حالات التأكسد', schedule: 'السبت والثلاثاء 6:30 م', mode: 'أونلاين', status: 'completed' },
        { id: 'l-3', subject: 'أحياء', title: 'الحركة في النبات والإنسان', schedule: 'الإثنين والخميس 5:00 م', mode: 'سنتر', status: 'upcoming' },
        { id: 'l-4', subject: 'عربي', title: 'الوحدة الثانية - المشتقات العاملة', schedule: 'الجمعة 2:00 م', mode: 'أونلاين', status: 'upcoming' }
      ];
    }

    /*************************************************************************
     * 3. App State
     *************************************************************************/
    function loadData() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && typeof parsed === 'object') {
            for (let d = 1; d <= TOTAL_DAYS; d++) {
              if (!Array.isArray(parsed[d])) parsed[d] = [];
            }
            return parsed;
          }
        }
      } catch (e) {
        console.warn('Could not load saved planner data:', e);
      }
      return createSamplePlan();
    }

    function saveData() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state.days));
      } catch (e) {
        console.warn('Could not save planner data:', e);
      }
    }

    let state = {
      days: loadData(),
      selectedDay: 1,
      filterStatus: 'all',
      filterSubject: 'all',
      editingTaskId: null,
      lessons: loadLessons(),
      lessonFilterStatus: 'all',
      lessonFilterSubject: 'all',
      editingLessonId: null,
      expandedSubjects: {},
      selectedLessonDays: []
    };

    function loadLessons() {
      try {
        const raw = localStorage.getItem(LESSONS_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (Array.isArray(parsed)) return parsed;
        }
      } catch (e) {
        console.warn('Could not load saved lessons:', e);
      }
      return createSampleLessons();
    }

    function saveLessons() {
      try {
        localStorage.setItem(LESSONS_KEY, JSON.stringify(state.lessons));
      } catch (e) {
        console.warn('Could not save lessons:', e);
      }
    }

    /*************************************************************************
     * 4. UI Helpers (Toast & Custom Confirm Modal)
     *************************************************************************/
    let toastTimer = null;
    function showToast(msg) {
      const toast = document.getElementById('toast');
      document.getElementById('toastText').textContent = msg;
      toast.classList.remove('hidden');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => toast.classList.add('hidden'), 2400);
    }

    let confirmCallback = null;
    function openConfirmModal(title, message, onConfirm) {
      document.getElementById('confirmTitle').textContent = title;
      document.getElementById('confirmMessage').textContent = message;
      confirmCallback = onConfirm;
      const modal = document.getElementById('confirmModal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }

    function closeConfirmModal() {
      const modal = document.getElementById('confirmModal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
      confirmCallback = null;
    }

    document.getElementById('confirmCancelBtn').addEventListener('click', closeConfirmModal);
    document.getElementById('confirmOkBtn').addEventListener('click', () => {
      if (typeof confirmCallback === 'function') confirmCallback();
      closeConfirmModal();
    });

    /*************************************************************************
     * 5. Theme Management (Dark / Light)
     *************************************************************************/
    function applyTheme(isDark) {
      const html = document.documentElement;
      const body = document.body;
      const icon = document.getElementById('themeIcon');
      const label = document.getElementById('themeLabel');

      if (isDark) {
        html.classList.add('dark');
        body.classList.remove('bg-mesh-light');
        body.classList.add('bg-mesh-dark');
        icon.setAttribute('data-lucide', 'sun');
        icon.className = 'w-4 h-4 text-amber-400';
        label.textContent = 'الوضع النهاري';
      } else {
        html.classList.remove('dark');
        body.classList.remove('bg-mesh-dark');
        body.classList.add('bg-mesh-light');
        icon.setAttribute('data-lucide', 'moon');
        icon.className = 'w-4 h-4 text-indigo-600';
        label.textContent = 'الوضع الليلي';
      }
      localStorage.setItem(THEME_KEY, isDark ? 'dark' : 'light');
      lucide.createIcons();
    }

    document.getElementById('themeToggleBtn').addEventListener('click', () => {
      applyTheme(!document.documentElement.classList.contains('dark'));
    });

    /*************************************************************************
     * 6. Rendering Functions
     *************************************************************************/
    function calculateStats() {
      let total = 0;
      let completed = 0;
      const bySubject = {};
      SUBJECTS.forEach(s => { bySubject[s.name] = { total: 0, completed: 0 }; });

      for (let d = 1; d <= TOTAL_DAYS; d++) {
        for (const task of state.days[d]) {
          total++;
          if (task.completed) completed++;
          if (bySubject[task.subject]) {
            bySubject[task.subject].total++;
            if (task.completed) bySubject[task.subject].completed++;
          }
        }
      }

      // Compute best/current consecutive streak of days with at least 1 completed task
      let currentStreak = 0;
      let running = 0;
      for (let d = 1; d <= TOTAL_DAYS; d++) {
        const hasDone = state.days[d].some(t => t.completed);
        if (hasDone) {
          running++;
          if (running > currentStreak) currentStreak = running;
        } else {
          running = 0;
        }
      }

      return { total, completed, bySubject, currentStreak };
    }

    function renderDashboard() {
      const { total, completed, bySubject, currentStreak } = calculateStats();
      const pct = total === 0 ? 0 : Math.round((completed / total) * 100);

      document.getElementById('overallPercentText').textContent = `${pct}%`;
      document.getElementById('completedCountText').textContent = `${completed} / ${total}`;
      document.getElementById('streakCountText').textContent = currentStreak;

      const circumference = 163.36;
      const offset = circumference - (pct / 100) * circumference;
      document.getElementById('overallRing').setAttribute('stroke-dashoffset', offset);

      const container = document.getElementById('subjectProgressContainer');
      container.innerHTML = SUBJECTS.map(sub => {
        const st = bySubject[sub.name];
        const spct = st.total === 0 ? 0 : Math.round((st.completed / st.total) * 100);
        return `
          <div class="rounded-2xl p-3 bg-slate-100/80 dark:bg-slate-900/60 border border-slate-200/70 dark:border-slate-700/50 space-y-2">
            <div class="flex items-center justify-between text-xs font-extrabold">
              <span class="flex items-center gap-1.5"><span>${sub.icon}</span><span>${sub.name}</span></span>
              <span class="text-slate-600 dark:text-slate-300">${spct}%</span>
            </div>
            <div class="w-full h-2 rounded-full bg-slate-200 dark:bg-slate-800 overflow-hidden">
              <div class="progress-bar-fill h-full rounded-full ${sub.bar}" style="width: ${spct}%"></div>
            </div>
            <p class="text-[10px] font-bold text-slate-500 dark:text-slate-400">${st.completed} من ${st.total} مهمة</p>
          </div>
        `;
      }).join('');
    }

    function renderDaysGrid() {
      const grid = document.getElementById('daysGrid');
      let html = '';

      for (let d = 1; d <= TOTAL_DAYS; d++) {
        const tasks = state.days[d];
        const done = tasks.filter(t => t.completed).length;
        const total = tasks.length;
        const isActive = d === state.selectedDay;

        let statusDot = 'bg-slate-400/50';
        let statusBg = 'bg-slate-100/70 dark:bg-slate-900/50 border-slate-200/80 dark:border-slate-700/50';
        if (total > 0 && done === total) {
          statusDot = 'bg-emerald-500';
          statusBg = 'bg-emerald-500/10 border-emerald-500/35';
        } else if (total > 0) {
          statusDot = 'bg-amber-500';
          statusBg = 'bg-amber-500/5 dark:bg-amber-500/10 border-amber-500/25';
        }

        html += `
          <button
            onclick="selectDay(${d})"
            class="day-pill rounded-2xl p-2.5 border text-right flex flex-col justify-between gap-1.5 ${statusBg} ${isActive ? 'day-pill-active bg-blue-500/15 dark:bg-blue-500/20' : ''}"
          >
            <div class="flex items-center justify-between w-full">
              <span class="text-xs font-black ${isActive ? 'text-blue-600 dark:text-blue-400' : ''}">يوم ${d}</span>
              <span class="w-2 h-2 rounded-full ${statusDot}"></span>
            </div>
            <div class="text-[10px] font-bold text-slate-500 dark:text-slate-400">
              ${total === 0 ? 'لا مهام' : `${done}/${total} مكتمل`}
            </div>
          </button>
        `;
      }

      grid.innerHTML = html;
    }

    function renderTasks() {
      const day = state.selectedDay;
      const allDayTasks = state.days[day];
      const doneCount = allDayTasks.filter(t => t.completed).length;

      document.getElementById('selectedDayTitle').textContent = `اليوم ${day}`;
      document.getElementById('formDayLabel').textContent = `اليوم ${day}`;
      document.getElementById('selectedDayBadge').textContent = `${doneCount} / ${allDayTasks.length} مكتمل`;
      const filtered = allDayTasks.filter(t => {
        const matchStatus =
          state.filterStatus === 'all' ||
          (state.filterStatus === 'completed' && t.completed) ||
          (state.filterStatus === 'pending' && !t.completed);
        const matchSubject =
          state.filterSubject === 'all' || t.subject === state.filterSubject;
        return matchStatus && matchSubject;
      });

      const container = document.getElementById('tasksListContainer');
      if (filtered.length === 0) {
        container.innerHTML = `
          <div class="rounded-2xl border border-dashed border-slate-300 dark:border-slate-700 py-12 px-4 text-center">
            <div class="w-12 h-12 rounded-2xl bg-slate-200/70 dark:bg-slate-800/80 text-slate-400 flex items-center justify-center mx-auto mb-3">
              <i data-lucide="inbox" class="w-6 h-6"></i>
            </div>
            <p class="text-sm font-extrabold text-slate-600 dark:text-slate-300">لا توجد مهام مطابقة للعرض في اليوم ${day}</p>
            <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">أضف مهمة جديدة من النموذج الجانبي أو غيّر الفلتر</p>
          </div>
        `;
        lucide.createIcons();
        return;
      }

      container.innerHTML = filtered.map(task => {
        const sub = SUBJECT_MAP[task.subject] || SUBJECTS[0];
        const typeCls = TYPE_BADGES[task.type] || 'bg-slate-500/15 text-slate-600 dark:text-slate-300';
        return `
          <div class="animate-in rounded-2xl p-4 border transition-all flex items-start gap-3.5 ${
            task.completed
              ? 'bg-emerald-500/5 border-emerald-500/25 opacity-80'
              : 'bg-slate-100/70 dark:bg-slate-900/55 border-slate-200/80 dark:border-slate-700/50 hover:border-blue-500/40'
          }">
            <input
              type="checkbox"
              class="task-check mt-1"
              ${task.completed ? 'checked' : ''}
              onchange="toggleTask('${task.id}')"
              aria-label="تحديد كمكتمل"
            />
            <div class="flex-1 min-w-0 space-y-2">
              <div class="flex flex-wrap items-center gap-2">
                <span class="text-[11px] font-extrabold px-2.5 py-0.5 rounded-full border ${sub.badge}">
                  ${sub.icon} ${task.subject}
                </span>
                <span class="text-[11px] font-bold px-2.5 py-0.5 rounded-full ${typeCls}">
                  ${task.type}
                </span>
                ${task.duration ? `
                  <span class="text-[11px] font-bold text-slate-500 dark:text-slate-400 flex items-center gap-1">
                    <i data-lucide="clock" class="w-3 h-3"></i>
                    ${escapeHtml(task.duration)}
                  </span>
                ` : ''}
              </div>

              <h4 class="text-sm sm:text-base font-extrabold leading-snug ${task.completed ? 'line-through text-slate-500 dark:text-slate-400' : ''}">
                ${escapeHtml(task.title)}
              </h4>

              ${task.notes ? `
                <p class="text-xs text-slate-600 dark:text-slate-400 leading-relaxed bg-slate-200/50 dark:bg-slate-800/50 rounded-xl px-3 py-1.5">
                  ${escapeHtml(task.notes)}
                </p>
              ` : ''}
            </div>

            <div class="flex items-center gap-1 flex-shrink-0">
              <button onclick="startEditTask('${task.id}')" title="تعديل المهمة" class="p-2 rounded-xl hover:bg-blue-500/15 text-slate-500 hover:text-blue-500 transition">
                <i data-lucide="pencil" class="w-4 h-4"></i>
              </button>
              <button onclick="deleteTask('${task.id}')" title="حذف المهمة" class="p-2 rounded-xl hover:bg-rose-500/15 text-slate-500 hover:text-rose-500 transition">
                <i data-lucide="trash-2" class="w-4 h-4"></i>
              </button>
            </div>
          </div>
        `;
      }).join('');

      lucide.createIcons();
    }

    function escapeHtml(str) {
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    function renderAll() {
      renderDashboard();
      renderDaysGrid();
      renderTasks();
    }

    /*************************************************************************
     * 7. Day Selection & CRUD Actions
     *************************************************************************/
    window.selectDay = function(day) {
      if (day < 1) day = 1;
      if (day > TOTAL_DAYS) day = TOTAL_DAYS;
      state.selectedDay = day;
      resetForm();
      renderDaysGrid();
      renderTasks();
    };

    document.getElementById('prevDayBtn').addEventListener('click', () => selectDay(state.selectedDay - 1));
    document.getElementById('nextDayBtn').addEventListener('click', () => selectDay(state.selectedDay + 1));

    window.toggleTask = function(taskId) {
      const task = state.days[state.selectedDay].find(t => t.id === taskId);
      if (!task) return;
      task.completed = !task.completed;
      saveData();
      renderAll();
      showToast(task.completed ? 'عاش! تم إنجاز المهمة ✅' : 'تم إلغاء تحديد المهمة');
    };

    window.deleteTask = function(taskId) {
      openConfirmModal('حذف المهمة', 'هل أنت متأكد من حذف هذه المهمة نهائيًا؟', () => {
        state.days[state.selectedDay] = state.days[state.selectedDay].filter(t => t.id !== taskId);
        if (state.editingTaskId === taskId) resetForm();
        saveData();
        renderAll();
        showToast('تم حذف المهمة');
      });
    };

    window.startEditTask = function(taskId) {
      const task = state.days[state.selectedDay].find(t => t.id === taskId);
      if (!task) return;
      state.editingTaskId = task.id;
      document.getElementById('taskTitleInput').value = task.title;
      document.getElementById('taskSubjectInput').value = task.subject;
      document.getElementById('taskTypeInput').value = task.type;
      document.getElementById('taskDurationInput').value = task.duration || '';
      document.getElementById('taskNotesInput').value = task.notes || '';
      document.getElementById('submitTaskLabel').textContent = 'حفظ التعديلات';
      document.getElementById('cancelEditBtn').classList.remove('hidden');
      document.getElementById('taskTitleInput').focus();
    };

    function resetForm() {
      state.editingTaskId = null;
      document.getElementById('taskForm').reset();
      document.getElementById('submitTaskLabel').textContent = 'إضافة إلى خطة اليوم';
      document.getElementById('cancelEditBtn').classList.add('hidden');
    }

    document.getElementById('cancelEditBtn').addEventListener('click', resetForm);

    document.getElementById('taskForm').addEventListener('submit', (e) => {
      e.preventDefault();
      const title = document.getElementById('taskTitleInput').value.trim();
      const subject = document.getElementById('taskSubjectInput').value;
      const type = document.getElementById('taskTypeInput').value;
      const duration = document.getElementById('taskDurationInput').value.trim();
      const notes = document.getElementById('taskNotesInput').value.trim();

      if (!title) return;

      if (state.editingTaskId) {
        const task = state.days[state.selectedDay].find(t => t.id === state.editingTaskId);
        if (task) {
          task.title = title;
          task.subject = subject;
          task.type = type;
          task.duration = duration;
          task.notes = notes;
          showToast('تم تعديل المهمة بنجاح');
        }
      } else {
        state.days[state.selectedDay].push({
          id: `t-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
          title,
          subject,
          type,
          duration,
          notes,
          completed: false
        });
        showToast('تمت إضافة المهمة إلى خطة اليوم');
      }

      saveData();
      resetForm();
      renderAll();
    });

    /*************************************************************************
     * 8. Reset All / Sample Plan Button
     *************************************************************************/
    document.getElementById('resetAllBtn').addEventListener('click', () => {
      openConfirmModal(
        'إعادة ضبط الخطة بالكامل',
        'سيتم مسح جميع مهامك الحالية وتقدمك في الـ 30 يوم والبدء بخطة فارغة جديدة. هل تريد المتابعة؟',
        () => {
          for (let d = 1; d <= TOTAL_DAYS; d++) state.days[d] = [];
          state.selectedDay = 1;
          saveData();
          resetForm();
          renderAll();
          showToast('تم مسح جميع المهام وإعادة الضبط');
        }
      );
    });

    /*************************************************************************
     * 9. Filter Buttons
     *************************************************************************/
    document.querySelectorAll('.status-filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        state.filterStatus = btn.dataset.status;
        document.querySelectorAll('.status-filter-btn').forEach(b => {
          b.className = 'status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-300 dark:hover:bg-slate-700';
        });
        btn.className = 'status-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-blue-600 text-white shadow-sm';
        renderTasks();
      });
    });

    document.querySelectorAll('.subject-filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        state.filterSubject = btn.dataset.subject;
        document.querySelectorAll('.subject-filter-btn').forEach(b => {
          b.className = 'subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300';
        });
        btn.className = 'subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-indigo-600 text-white shadow-sm';
        renderTasks();
      });
    });

    /*************************************************************************
     * 10. Built-in Pomodoro Focus Timer
     *************************************************************************/
    let pomoMode = 'focus'; // 'focus' | 'break'
    let pomoRunning = false;
    let pomoInterval = null;
    let pomoTotalSeconds = 25 * 60;
    let pomoRemainingSeconds = 25 * 60;

    function updateTimerUI() {
      const mins = Math.floor(pomoRemainingSeconds / 60);
      const secs = pomoRemainingSeconds % 60;
      document.getElementById('timerDisplay').textContent =
        `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;

      const pct = pomoTotalSeconds > 0 ? (pomoRemainingSeconds / pomoTotalSeconds) * 100 : 0;
      const bar = document.getElementById('timerProgressBar');
      bar.style.width = `${pct}%`;
      bar.className = pomoMode === 'focus'
        ? 'h-full bg-gradient-to-l from-blue-500 to-indigo-500 rounded-full transition-all duration-500'
        : 'h-full bg-gradient-to-l from-emerald-500 to-teal-500 rounded-full transition-all duration-500';
    }

    function setPomoMode(mode) {
      pomoMode = mode;
      stopTimer();
      const focusMins = Math.max(1, parseInt(document.getElementById('focusMinutesInput').value, 10) || 25);
      const breakMins = Math.max(1, parseInt(document.getElementById('breakMinutesInput').value, 10) || 5);
      pomoTotalSeconds = (mode === 'focus' ? focusMins : breakMins) * 60;
      pomoRemainingSeconds = pomoTotalSeconds;

      const focusTab = document.getElementById('pomoFocusTab');
      const breakTab = document.getElementById('pomoBreakTab');
      const badge = document.getElementById('pomodoroModeBadge');

      if (mode === 'focus') {
        focusTab.className = 'py-1.5 rounded-xl text-xs font-extrabold transition bg-white dark:bg-slate-800 shadow-sm text-blue-600 dark:text-blue-400';
        breakTab.className = 'py-1.5 rounded-xl text-xs font-extrabold transition text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white';
        badge.textContent = 'مذاكرة';
        badge.className = 'text-[11px] font-bold px-2.5 py-1 rounded-full bg-blue-500/15 text-blue-600 dark:text-blue-400';
      } else {
        breakTab.className = 'py-1.5 rounded-xl text-xs font-extrabold transition bg-white dark:bg-slate-800 shadow-sm text-emerald-600 dark:text-emerald-400';
        focusTab.className = 'py-1.5 rounded-xl text-xs font-extrabold transition text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white';
        badge.textContent = 'استراحة';
        badge.className = 'text-[11px] font-bold px-2.5 py-1 rounded-full bg-emerald-500/15 text-emerald-600 dark:text-emerald-400';
      }
      updateTimerUI();
    }

    function playBeep() {
      try {
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(880, ctx.currentTime);
        gain.gain.setValueAtTime(0.15, ctx.currentTime);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.35);
      } catch (e) { /* Ignore if audio blocked */ }
    }

    function stopTimer() {
      pomoRunning = false;
      clearInterval(pomoInterval);
      document.getElementById('timerStartLabel').textContent = 'ابدأ';
      document.getElementById('timerPlayIcon').setAttribute('data-lucide', 'play');
      lucide.createIcons();
    }

    document.getElementById('timerStartPauseBtn').addEventListener('click', () => {
      if (pomoRunning) {
        stopTimer();
      } else {
        pomoRunning = true;
        document.getElementById('timerStartLabel').textContent = 'إيقاف مؤقت';
        document.getElementById('timerPlayIcon').setAttribute('data-lucide', 'pause');
        lucide.createIcons();

        pomoInterval = setInterval(() => {
          if (pomoRemainingSeconds > 0) {
            pomoRemainingSeconds--;
            updateTimerUI();
          } else {
            playBeep();
            stopTimer();
            const nextMode = pomoMode === 'focus' ? 'break' : 'focus';
            showToast(pomoMode === 'focus' ? 'انتهت جلسة التركيز! خُد استراحة قصيرة ☕' : 'انتهت الاستراحة! يلا نرجع نذاكر 💪');
            setPomoMode(nextMode);
          }
        }, 1000);
      }
    });

    document.getElementById('timerResetBtn').addEventListener('click', () => setPomoMode(pomoMode));
    document.getElementById('pomoFocusTab').addEventListener('click', () => setPomoMode('focus'));
    document.getElementById('pomoBreakTab').addEventListener('click', () => setPomoMode('break'));
    document.getElementById('focusMinutesInput').addEventListener('change', () => {
      if (pomoMode === 'focus' && !pomoRunning) setPomoMode('focus');
    });
    document.getElementById('breakMinutesInput').addEventListener('change', () => {
      if (pomoMode === 'break' && !pomoRunning) setPomoMode('break');
    });

    /*************************************************************************
     * 11. Lessons & Schedules (دروسي ومواعيدها) Logic
     *************************************************************************/
    window.switchMainTab = function(tab) {
      const plannerView = document.getElementById('plannerView');
      const lessonsView = document.getElementById('lessonsView');
      const navPlannerBtn = document.getElementById('navPlannerBtn');
      const navLessonsBtn = document.getElementById('navLessonsBtn');

      const activeClass = 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 bg-gradient-to-l from-blue-600 to-indigo-600 text-white shadow-lg shadow-blue-600/25';
      const inactiveClass = 'flex-1 py-2.5 px-4 rounded-xl text-sm font-extrabold transition flex items-center justify-center gap-2 text-slate-600 dark:text-slate-300 hover:bg-slate-200/70 dark:hover:bg-slate-800/70';

      if (tab === 'lessons') {
        plannerView.classList.add('hidden');
        lessonsView.classList.remove('hidden');
        navLessonsBtn.className = activeClass;
        navPlannerBtn.className = inactiveClass;
        renderLessons();
      } else {
        lessonsView.classList.add('hidden');
        plannerView.classList.remove('hidden');
        navPlannerBtn.className = activeClass;
        navLessonsBtn.className = inactiveClass;
      }
      lucide.createIcons();
    };

    function renderLessons() {
      const total = state.lessons.length;
      const backlog = state.lessons.filter(l => l.status === 'backlog').length;
      const completed = state.lessons.filter(l => l.status === 'completed').length;
      const upcoming = state.lessons.filter(l => l.status === 'upcoming').length;

      document.getElementById('lessonTotalCount').textContent = total;
      document.getElementById('lessonBacklogCount').textContent = backlog;
      document.getElementById('lessonCompletedCount').textContent = completed;
      document.getElementById('lessonUpcomingCount').textContent = upcoming;

      const navBadge = document.getElementById('navBacklogCount');
      if (backlog > 0) {
        navBadge.textContent = backlog;
        navBadge.classList.remove('hidden');
      } else {
        navBadge.classList.add('hidden');
      }

      const filtered = state.lessons.filter(l => {
        const matchStatus = state.lessonFilterStatus === 'all' || l.status === state.lessonFilterStatus;
        const matchSubject = state.lessonFilterSubject === 'all' || l.subject === state.lessonFilterSubject;
        return matchStatus && matchSubject;
      });

      const container = document.getElementById('lessonsListContainer');
      if (filtered.length === 0) {
        container.innerHTML = `
          <div class="rounded-2xl border border-dashed border-slate-300 dark:border-slate-700 py-12 px-4 text-center">
            <div class="w-12 h-12 rounded-2xl bg-slate-200/70 dark:bg-slate-800/80 text-slate-400 flex items-center justify-center mx-auto mb-3">
              <i data-lucide="book-x" class="w-6 h-6"></i>
            </div>
            <p class="text-sm font-extrabold text-slate-600 dark:text-slate-300">لا توجد دروس مطابقة للعرض</p>
            <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">أضف درسًا جديدًا من النموذج الجانبي أو غيّر الفلتر</p>
          </div>
        `;
        lucide.createIcons();
        return;
      }

      // تجميع الدروس بحيث تكون كل مادة في قسم مستقل لوحدها (قابل للفتح والإغلاق)
      const groupedHtml = SUBJECTS.map(sub => {
        const subjectLessons = filtered.filter(l => l.subject === sub.name);
        if (subjectLessons.length === 0) return '';

        const subTotal = subjectLessons.length;
        const subBacklog = subjectLessons.filter(l => l.status === 'backlog').length;
        const subCompleted = subjectLessons.filter(l => l.status === 'completed').length;
        const subUpcoming = subjectLessons.filter(l => l.status === 'upcoming').length;
        const isExpanded = !!state.expandedSubjects[sub.name];

        const cardsHtml = subjectLessons.map(lesson => {
          const stMeta = LESSON_STATUS_META[lesson.status] || LESSON_STATUS_META.upcoming;
          const modeIcon = lesson.mode === 'سنتر' ? '🏫' : '💻';

          return `
            <div class="animate-in rounded-2xl p-4 border transition-all space-y-3 ${stMeta.cardBorder}">
              <div class="flex items-start justify-between gap-3">
                <div class="space-y-2 flex-1 min-w-0">
                  <div class="flex flex-wrap items-center gap-2">
                    <span class="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-slate-200/80 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                      ${modeIcon} ${escapeHtml(lesson.mode)}
                    </span>
                    <span class="text-[11px] font-extrabold px-2.5 py-0.5 rounded-full border ${stMeta.cls}">
                      ${stMeta.icon} ${stMeta.label}
                    </span>
                  </div>

                  <h4 class="text-sm sm:text-base font-extrabold leading-snug ${lesson.status === 'completed' ? 'line-through text-slate-500 dark:text-slate-400' : ''}">
                    ${escapeHtml(lesson.title)}
                  </h4>

                  <p class="text-xs font-bold text-slate-600 dark:text-slate-300 flex items-center gap-1.5">
                    <i data-lucide="calendar-clock" class="w-3.5 h-3.5 text-indigo-500"></i>
                    <span>الموعد الأصلي: ${escapeHtml(lesson.schedule)}</span>
                    ${lesson.duration ? `<span class="text-slate-400">•</span><span>المدة: ${escapeHtml(lesson.duration)}</span>` : ''}
                  </p>
                </div>

                <div class="flex items-center gap-1 flex-shrink-0">
                  <button onclick="startEditLesson('${lesson.id}')" title="تعديل الدرس" class="p-2 rounded-xl hover:bg-blue-500/15 text-slate-500 hover:text-blue-500 transition">
                    <i data-lucide="pencil" class="w-4 h-4"></i>
                  </button>
                  <button onclick="deleteLesson('${lesson.id}')" title="حذف الدرس" class="p-2 rounded-xl hover:bg-rose-500/15 text-slate-500 hover:text-rose-500 transition">
                    <i data-lucide="trash-2" class="w-4 h-4"></i>
                  </button>
                </div>
              </div>

              <!-- Quick One-Click Status Actions -->
              <div class="flex flex-wrap items-center gap-2 pt-1">
                <button onclick="setLessonStatus('${lesson.id}', 'completed')" class="px-3 py-1.5 rounded-xl text-xs font-extrabold border transition ${
                  lesson.status === 'completed'
                    ? 'bg-emerald-600 text-white border-emerald-600'
                    : 'bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 border-emerald-500/25 hover:bg-emerald-500/20'
                }">
                  ✅ خلص
                </button>
                <button onclick="setLessonStatus('${lesson.id}', 'backlog')" class="px-3 py-1.5 rounded-xl text-xs font-extrabold border transition ${
                  lesson.status === 'backlog'
                    ? 'bg-rose-600 text-white border-rose-600'
                    : 'bg-rose-500/10 text-rose-600 dark:text-rose-400 border-rose-500/25 hover:bg-rose-500/20'
                }">
                  🚨 متراكم
                </button>
                <button onclick="setLessonStatus('${lesson.id}', 'upcoming')" class="px-3 py-1.5 rounded-xl text-xs font-extrabold border transition ${
                  lesson.status === 'upcoming'
                    ? 'bg-amber-500 text-white border-amber-500'
                    : 'bg-amber-500/10 text-amber-600 dark:text-amber-400 border-amber-500/25 hover:bg-amber-500/20'
                }">
                  ⏳ في ميعاده
                </button>
              </div>
            </div>
          `;
        }).join('');

        return `
          <div class="rounded-2xl border border-slate-200/80 dark:border-slate-700/60 bg-slate-100/60 dark:bg-slate-900/45 overflow-hidden">
            <button
              type="button"
              onclick="toggleSubjectGroup('${sub.name}')"
              class="w-full p-4 flex flex-wrap items-center justify-between gap-3 text-right hover:bg-slate-200/60 dark:hover:bg-slate-800/60 transition"
            >
              <div class="flex items-center gap-2.5">
                <span class="text-xl">${sub.icon}</span>
                <div>
                  <h3 class="text-sm sm:text-base font-black">${sub.name}</h3>
                  <p class="text-[11px] font-bold text-slate-500 dark:text-slate-400">
                    إجمالي: ${subTotal} • متراكم: ${subBacklog} • خلص: ${subCompleted} • في ميعاده: ${subUpcoming}
                  </p>
                </div>
              </div>
              <div class="flex items-center gap-2">
                ${subBacklog > 0 ? `<span class="text-[11px] font-black px-2.5 py-0.5 rounded-full bg-rose-500/15 text-rose-600 dark:text-rose-400 border border-rose-500/30">${subBacklog} متراكم</span>` : ''}
                <i data-lucide="${isExpanded ? 'chevron-up' : 'chevron-down'}" class="w-5 h-5 text-slate-500"></i>
              </div>
            </button>
            ${isExpanded ? `<div class="p-4 pt-0 space-y-3">${cardsHtml}</div>` : ''}
          </div>
        `;
      }).join('');

      container.innerHTML = groupedHtml;
      lucide.createIcons();
    }

    window.startEditTask = function(taskId) {
      const task = state.days[state.selectedDay].find(t => t.id === taskId);
      if (!task) return;
      state.editingTaskId = task.id;
      document.getElementById('taskTitleInput').value = task.title;
      document.getElementById('taskSubjectInput').value = task.subject;
      document.getElementById('taskTypeInput').value = task.type;
      setTaskDurationControls(task.duration || '');
      document.getElementById('taskNotesInput').value = task.notes || '';
      document.getElementById('submitTaskLabel').textContent = 'حفظ التعديلات';
      document.getElementById('cancelEditBtn').classList.remove('hidden');
      document.getElementById('taskTitleInput').focus();
    };

    function syncTaskDurationControls() {
      const h = document.getElementById('taskDurationHoursSelect').value;
      const m = document.getElementById('taskDurationMinutesSelect').value;
      const hidden = document.getElementById('taskDurationInput');
      const parts = [];
      if (h) parts.push(h === '1' ? 'ساعة واحدة' : h === '1.5' ? 'ساعة ونصف' : `${h} ساعات`);
      if (m) parts.push(`${m} دقيقة`);
      hidden.value = parts.join(' و ');
    }

    function setTaskDurationControls(durationText) {
      const hSel = document.getElementById('taskDurationHoursSelect');
      const mSel = document.getElementById('taskDurationMinutesSelect');
      const hidden = document.getElementById('taskDurationInput');
      hidden.value = durationText || '';
      hSel.value = '';
      mSel.value = '';
      if (!durationText) return;
      if (durationText.includes('ساعة ونصف')) hSel.value = '1.5';
      else if (durationText.includes('ساعة واحدة')) hSel.value = '1';
      else if (durationText.includes('ساعتان')) hSel.value = '2';
      else {
        const hrMatch = durationText.match(/(\d+)\s*ساعات/);
        if (hrMatch && ['3', '4', '5', '6', '7', '8'].includes(hrMatch[1])) {
          hSel.value = hrMatch[1];
        }
      }
      const minMatch = durationText.match(/(\d+)\s*دقيقة/);
      if (minMatch && ['15', '30', '45', '60', '90'].includes(minMatch[1])) {
        mSel.value = minMatch[1];
      }
    }

    function resetForm() {
      state.editingTaskId = null;
      document.getElementById('taskForm').reset();
      setTaskDurationControls('');
      document.getElementById('submitTaskLabel').textContent = 'إضافة إلى خطة اليوم';
      document.getElementById('cancelEditBtn').classList.add('hidden');
    }

    window.toggleSubjectGroup = function(subjectName) {
      state.expandedSubjects[subjectName] = !state.expandedSubjects[subjectName];
      renderLessons();
    };

    window.setLessonStatus = function(lessonId, status) {
      const lesson = state.lessons.find(l => l.id === lessonId);
      if (!lesson) return;
      lesson.status = status;
      saveLessons();
      renderLessons();
      const labels = { completed: 'عاش! تم تحديد الدرس كـ خلص ✅', backlog: 'تم تعليم الدرس كـ متراكم 🚨', upcoming: 'تم تحديث حالة الدرس: في ميعاده ⏳' };
      showToast(labels[status] || 'تم تحديث الحالة');
    };

    window.deleteLesson = function(lessonId) {
      openConfirmModal('حذف الدرس', 'هل أنت متأكد من حذف هذا الدرس من جدولك؟', () => {
        state.lessons = state.lessons.filter(l => l.id !== lessonId);
        if (state.editingLessonId === lessonId) resetLessonForm();
        saveLessons();
        renderLessons();
        showToast('تم حذف الدرس');
      });
    };

    window.startEditLesson = function(lessonId) {
      const lesson = state.lessons.find(l => l.id === lessonId);
      if (!lesson) return;
      state.editingLessonId = lesson.id;
      document.getElementById('lessonTitleInput').value = lesson.title;
      document.getElementById('lessonSubjectInput').value = lesson.subject;
      document.getElementById('lessonModeInput').value = lesson.mode;
      parseScheduleToPicker(lesson.schedule);
      document.getElementById('lessonDurationSelect').value = lesson.duration || '';
      document.getElementById('lessonDurationInput').value = lesson.duration || '';
      document.getElementById('lessonStatusInput').value = lesson.status;
      document.getElementById('lessonFormHeading').textContent = 'تعديل الدرس';
      document.getElementById('submitLessonLabel').textContent = 'حفظ التعديلات';
      document.getElementById('cancelLessonEditBtn').classList.remove('hidden');
      document.getElementById('lessonTitleInput').focus();
    };

    const WEEK_DAYS = ['السبت', 'الأحد', 'الإثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة'];

    function syncSchedulePickerUI() {
      document.querySelectorAll('.lesson-day-chip').forEach(btn => {
        const active = state.selectedLessonDays.includes(btn.dataset.day);
        btn.className = active
          ? 'lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-blue-600 bg-blue-600 text-white shadow-sm transition'
          : 'lesson-day-chip py-1.5 px-1 rounded-xl text-[11px] font-extrabold border border-slate-300/70 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:border-blue-500 transition';
      });

      const hour = document.getElementById('lessonHourInput').value;
      const minute = document.getElementById('lessonMinuteInput').value;
      const period = document.getElementById('lessonPeriodInput').value;
      const preview = document.getElementById('lessonSchedulePreview');
      const hidden = document.getElementById('lessonScheduleInput');

      if (state.selectedLessonDays.length === 0) {
        hidden.value = '';
        preview.textContent = 'اختر يومًا واحدًا أو أكثر لعرض الموعد';
      } else {
        const orderedDays = WEEK_DAYS.filter(d => state.selectedLessonDays.includes(d));
        const scheduleText = `${orderedDays.join(' و')} ${hour}:${minute} ${period}`;
        hidden.value = scheduleText;
        preview.textContent = `الموعد المحدد: ${scheduleText}`;
      }
    }

    function parseScheduleToPicker(scheduleText) {
      const text = String(scheduleText || '');
      state.selectedLessonDays = WEEK_DAYS.filter(d => text.includes(d));

      const timeMatch = text.match(/(\d{1,2}):(\d{2})\s*([صم])?/);
      if (timeMatch) {
        const hourEl = document.getElementById('lessonHourInput');
        const minEl = document.getElementById('lessonMinuteInput');
        const periodEl = document.getElementById('lessonPeriodInput');
        hourEl.value = String(parseInt(timeMatch[1], 10));
        minEl.value = ['00', '15', '30', '45'].includes(timeMatch[2]) ? timeMatch[2] : '00';
        periodEl.value = timeMatch[3] === 'ص' ? 'ص' : 'م';
      }
      syncSchedulePickerUI();
    }

    document.querySelectorAll('.lesson-day-chip').forEach(btn => {
      btn.addEventListener('click', () => {
        const day = btn.dataset.day;
        if (state.selectedLessonDays.includes(day)) {
          state.selectedLessonDays = state.selectedLessonDays.filter(d => d !== day);
        } else {
          state.selectedLessonDays.push(day);
        }
        syncSchedulePickerUI();
      });
    });

    ['lessonHourInput', 'lessonMinuteInput', 'lessonPeriodInput'].forEach(id => {
      document.getElementById(id).addEventListener('change', syncSchedulePickerUI);
    });

    function resetLessonForm() {
      state.editingLessonId = null;
      document.getElementById('lessonForm').reset();
      state.selectedLessonDays = [];
      document.getElementById('lessonHourInput').value = '4';
      document.getElementById('lessonMinuteInput').value = '00';
      document.getElementById('lessonPeriodInput').value = 'م';
      document.getElementById('lessonDurationSelect').value = '';
      document.getElementById('lessonDurationInput').value = '';
      syncSchedulePickerUI();
      document.getElementById('lessonFormHeading').textContent = 'إضافة درس جديد';
      document.getElementById('submitLessonLabel').textContent = 'إضافة الدرس';
      document.getElementById('cancelLessonEditBtn').classList.add('hidden');
    }

    document.getElementById('lessonDurationSelect').addEventListener('change', (e) => {
      document.getElementById('lessonDurationInput').value = e.target.value;
    });
    document.querySelectorAll('.lesson-dur-chip').forEach(btn => {
      btn.addEventListener('click', () => {
        const val = btn.dataset.ldur;
        document.getElementById('lessonDurationSelect').value = val;
        document.getElementById('lessonDurationInput').value = val;
      });
    });

    document.querySelectorAll('.lesson-subject-filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        state.lessonFilterSubject = btn.dataset.lsubject;
        document.querySelectorAll('.lesson-subject-filter-btn').forEach(b => {
          b.className = 'lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-slate-200/70 dark:bg-slate-800 text-slate-700 dark:text-slate-300';
        });
        btn.className = 'lesson-subject-filter-btn px-3 py-1.5 rounded-xl text-xs font-extrabold transition bg-indigo-600 text-white shadow-sm';
        renderLessons();
      });
    });

    /*************************************************************************
     * 12. Initialize App
     *************************************************************************/
    const savedTheme = localStorage.getItem(THEME_KEY);
    applyTheme(savedTheme !== 'light');
    updateTimerUI();
    renderAll();
    renderLessons();
    lucide.createIcons();
  </script>
</body>
</html>
