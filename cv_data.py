"""ข้อมูลของหน้า RungseangCV (แนะนำตัวในฐานะนักศึกษา)

แก้ไขข้อมูล CV ที่ไฟล์นี้ได้เลย โดยไม่ต้องแก้ HTML
ข้อมูลทั้งหมดมาจากสิ่งที่ผู้ใช้เคยให้ไว้ ส่วนที่ยังไม่มีข้อมูล (เบอร์โทร, LinkedIn URL,
GitHub, รูปโปรไฟล์) ถูกเว้นไว้ ไม่เดาข้อมูลเอง

รูปโปรไฟล์: วางไฟล์ไว้ที่ static/img/profile.jpg หน้าเว็บจะแสดงรูปให้อัตโนมัติ
"""

PROFILE = {
    "name_th": "รุ่งแสง กองสุข",
    "name_en": "Rungseang Kongsuk",
    "nickname": "สีหนุ่ม",
    "initials": "RK",
    "headline": (
        "นักศึกษาชั้นปีที่ 4 สารสนเทศสถิติและวิทยาการข้อมูล มหาวิทยาลัยขอนแก่น | "
        "สนใจ Machine Learning · RAG Chatbot · Web Application"
    ),
    "location": "มหาวิทยาลัยขอนแก่น, ประเทศไทย",
    "email": "rungseang.ks@gmail.com",
    "highlights": [
        {"icon": "school", "text": "มหาวิทยาลัยขอนแก่น"},
        {"icon": "heart", "text": "CardiovasHora"},
    ],
    "about": [
        "สวัสดีครับ ผมรุ่งแสง (สีหนุ่ม) นักศึกษาชั้นปีที่ 4 หลักสูตรสารสนเทศสถิติและ"
        "วิทยาการข้อมูล มหาวิทยาลัยขอนแก่น คาดว่าจะสำเร็จการศึกษาเมษายน 2027",

        "ผมสนใจการนำสถิติและ Machine Learning มาสร้างระบบที่นำไปใช้งานได้จริง ทั้งโมเดลพยากรณ์ "
        "RAG Chatbot และ Web Application",

        "โครงงานปริญญาตรีของผมคือ CardiovasHora แพลตฟอร์ม AI พยากรณ์ความเสี่ยงการเสียชีวิต"
        "จากโรคหัวใจและหลอดเลือดภายใน 10 ปี ด้วยสาร TMAO ในเลือด และตอนนี้กำลังเรียนวิชา "
        "AI Prototyping",
    ],
    "interests": [
        "Machine Learning",
        "RAG Chatbot",
        "Web Application",
        "ระบบที่นำไปใช้งานได้จริง",
    ],
}

EDUCATION = [
    {
        "icon": "school",
        "title": "มหาวิทยาลัยขอนแก่น",
        "org": "ปริญญาตรี · หลักสูตรสารสนเทศสถิติและวิทยาการข้อมูล",
        "type": "",
        "period": "ชั้นปีที่ 4 · คาดว่าจะสำเร็จการศึกษา เมษายน 2027",
        "bullets": [
            "ภาควิชาสถิติ",
            "โครงงานปริญญาตรี: CardiovasHora",
            "วิชาที่กำลังเรียน: AI Prototyping",
        ],
        "tags": [],
    },
]

PROJECTS = [
    {
        "icon": "heart",
        "title": "CardiovasHora — AI พยากรณ์ความเสี่ยงเสียชีวิตจากโรคหัวใจและหลอดเลือดด้วย TMAO",
        "org": "โครงงานปริญญาตรี มหาวิทยาลัยขอนแก่น",
        "type": "",
        "period": "มิ.ย. 2026 – มี.ค. 2027 · อยู่ระหว่างดำเนินการ",
        "bullets": [
            "พยากรณ์ความเสี่ยงการเสียชีวิตจาก CVD ภายใน 10 ปี ประกอบด้วย 3 ส่วน: โมเดลพยากรณ์ "
            "เว็บแอปประเมินความเสี่ยงแบบเรียลไทม์ และ AI chatbot สุขภาพ (LLM + RAG)",
            "ข้อมูล EGAT cohort 713 ราย (ตรวจ พ.ศ. 2550–2552 ติดตามผลถึง 31 ธ.ค. 2562) "
            "ตัวแปรทำนายใช้ชุด Thai CV Risk Score ร่วมกับค่า TMAO",
            "วิธีการ: Supervised Machine Learning ประเมินด้วย Stratified k-Fold CV และ Grid Search "
            "ส่วน chatbot ค้นข้อมูลจาก PubMed Central",
        ],
        "tags": ["Machine Learning", "RAG", "LLM", "Web Application"],
    },
    {
        "icon": "globe",
        "title": "RungseangCV — เว็บ CV ส่วนตัว (หน้านี้)",
        "org": "วิชา AI Prototyping",
        "type": "Flask",
        "period": "ธ.ค. 2026",
        "bullets": [
            "สร้างด้วย Flask + HTML + CSS + JavaScript เป็นส่วนต่อยอดจากแอป myfirstflask",
        ],
        "tags": ["Flask", "HTML", "CSS", "JavaScript"],
    },
]

HONORS = [
    {
        "icon": "award",
        "title": "รองชนะเลิศ — NSC 2026",
        "org": "ระดับประเทศ",
        "period": "2026",
    },
    {
        "icon": "award",
        "title": "เข้ารอบชิงชนะเลิศ — I-New Gen Award 2027 (วช.)",
        "org": "แข่งขันรอบชิงชนะเลิศ 2–6 ก.พ. 2027",
        "period": "2027",
    },
    {
        "icon": "award",
        "title": "เข้ารอบสัมภาษณ์ — STI Inventions Contest 2026",
        "org": "",
        "period": "2026",
    },
]

ACTIVITIES = [
    {
        "icon": "users",
        "title": "ฝ่ายทะเบียน — DataHub Camp 2026",
        "org": "ค่ายสาขาสถิติ คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น",
        "period": "วันจัดค่าย 14 พ.ย. 2026",
    },
]

SKILLS = [
    {
        "group": "Data & Machine Learning",
        "items": [
            "Python",
            "Statistics",
            "Supervised Machine Learning",
            "Stratified k-Fold CV",
            "Grid Search",
        ],
    },
    {
        "group": "AI / LLM",
        "items": ["RAG", "LLM Chatbot"],
    },
    {
        "group": "Web Development",
        "items": ["Flask", "HTML", "CSS", "JavaScript"],
    },
    {
        "group": "Tools",
        "items": ["VS Code", "Canva"],
    },
]
