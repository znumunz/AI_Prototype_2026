"""ข้อมูลของหน้า RungseangCV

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
        "นักศึกษาสารสนเทศสถิติและวิทยาการข้อมูล มหาวิทยาลัยขอนแก่น | "
        "Machine Learning · RAG Chatbot · Web Application"
    ),
    "location": "มหาวิทยาลัยขอนแก่น, ประเทศไทย",
    "email": "rungseang.ks@gmail.com",
    "highlights": [
        {"icon": "school", "text": "มหาวิทยาลัยขอนแก่น"},
        {"icon": "code", "text": "CardiovasHora"},
    ],
    "about": [
        "นักศึกษาชั้นปีที่ 4 หลักสูตรสารสนเทศสถิติและวิทยาการข้อมูล มหาวิทยาลัยขอนแก่น "
        "(คาดว่าจะสำเร็จการศึกษา เมษายน 2027) สนใจงานด้าน Machine Learning, RAG Chatbot "
        "และ Web Application โดยตั้งเป้าพัฒนาระบบที่นำไปใช้งานได้จริง",

        "โครงงานปริญญาตรีของผมคือ CardiovasHora แพลตฟอร์ม AI พยากรณ์ความเสี่ยงการเสียชีวิตจาก"
        "โรคหัวใจและหลอดเลือดภายใน 10 ปี ด้วยสาร TMAO ในเลือด ประกอบด้วยโมเดลพยากรณ์ "
        "เว็บแอปประเมินความเสี่ยง และ AI chatbot สุขภาพแบบ RAG",

        "ระหว่างเรียนรับงานวิเคราะห์ข้อมูลแบบ freelance และพัฒนาเว็บแอปให้ลูกค้าจริง "
        "ตอนนี้กำลังมองหางานตำแหน่ง Data Analyst / Data Scientist และ Logistics Officer "
        "พร้อมเริ่มงานพฤษภาคม 2027",
    ],
    "open_to_work": {
        "roles": ["Data Analyst", "Data Scientist", "Logistics Officer"],
        "start": "พฤษภาคม 2027",
    },
}

EXPERIENCE = [
    {
        "icon": "code",
        "title": "นักพัฒนาเว็บแอปพลิเคชัน (Freelance)",
        "org": "รับจ้างอิสระ",
        "type": "Freelance",
        "period": "ระหว่างการศึกษา",
        "bullets": [
            "พัฒนาเว็บเช็คชื่อ/เข้างานพนักงานให้ลูกค้า ครอบคลุมการลา การอนุมัติโดยหัวหน้า "
            "และ dashboard สรุป/วิเคราะห์ข้อมูล",
            "ใช้งานได้ทั้งมือถือและคอมพิวเตอร์ รองรับผู้ใช้ประมาณ 100 คนต่อวัน "
            "โดยเน้นความเสถียรสำหรับการใช้งานระยะยาว",
        ],
        "tags": ["Web Application", "Dashboard"],
    },
    {
        "icon": "chart",
        "title": "นักวิเคราะห์ข้อมูล (Freelance)",
        "org": "รับงานผ่าน Facebook",
        "type": "Freelance",
        "period": "ระหว่างการศึกษา",
        "bullets": [
            "รับงานวิเคราะห์ข้อมูลตามโจทย์ของลูกค้าควบคู่กับการเรียน",
        ],
        "tags": ["Data Analysis", "Statistics"],
    },
    {
        "icon": "briefcase",
        "title": "พนักงานเสิร์ฟ (Part-time)",
        "org": "ร้านอาหาร",
        "type": "Part-time",
        "period": "1 ปี 6 เดือน (ระหว่างการศึกษา)",
        "bullets": [
            "ทำงานนอกเวลาควบคู่กับการเรียนเป็นเวลา 1 ปี 6 เดือน",
        ],
        "tags": [],
    },
]

PROJECTS = [
    {
        "icon": "heart",
        "title": "CardiovasHora — AI พยากรณ์ความเสี่ยงเสียชีวิตจากโรคหัวใจและหลอดเลือดด้วย TMAO",
        "org": "โครงงานปริญญาตรี มหาวิทยาลัยขอนแก่น",
        "type": "โครงงานจบ",
        "period": "มิ.ย. 2026 – มี.ค. 2027",
        "bullets": [
            "พยากรณ์ความเสี่ยงการเสียชีวิตจาก CVD ภายใน 10 ปี ด้วยค่า TMAO ในเลือด "
            "ร่วมกับตัวแปรจากชุด Thai CV Risk Score (กำหนดตัวแปรล่วงหน้า)",
            "ข้อมูล EGAT cohort 713 ราย ตรวจ พ.ศ. 2550–2552 ติดตามผลถึง 31 ธ.ค. 2562 "
            "วิธีการ: Supervised ML ประเมินด้วย Stratified k-Fold CV และ Grid Search",
            "เว็บแอปประเมินความเสี่ยงแบบเรียลไทม์พร้อมจัดระดับความเสี่ยง และ AI chatbot สุขภาพ "
            "(LLM + RAG) ที่ค้นข้อมูลจาก PubMed Central เชื่อมกับผลพยากรณ์",
            "ออกแบบให้แพทย์ รพ.ศรีนครินทร์ คณะแพทยศาสตร์ มข. เป็นผู้ประเมิน chatbot",
        ],
        "tags": ["Machine Learning", "RAG", "LLM", "Web Application"],
    },
    {
        "icon": "wrench",
        "title": "Equipment Tracker Web App",
        "org": "ย้ายระบบจาก AppSheet เป็นเว็บแอป",
        "type": "กำลังดำเนินการ",
        "period": "พ.ย. 2026 – ปัจจุบัน",
        "bullets": [
            "ย้ายแอป AppSheet สำหรับเบิก/คืน/ซ่อม/ตรวจนับอุปกรณ์ขององค์กรไปเป็นเว็บแอป "
            "เพื่อให้สร้างบัญชีผู้ใช้ได้ไม่จำกัด ล็อกอินด้วยบัญชีของตัวเอง",
            "แบ่งสิทธิ์ 2 บทบาท (หัวหน้า / พนักงาน) และทำระบบ export Excel ก่อนลบข้อมูลรอบเดือน",
            "Stack: VS Code, Supabase (ฐานข้อมูล), Cloudflare (hosting) เริ่มจาก free tier",
        ],
        "tags": ["Supabase", "Cloudflare", "Web Application"],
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

EDUCATION = [
    {
        "icon": "school",
        "title": "มหาวิทยาลัยขอนแก่น",
        "org": "ปริญญาตรี · หลักสูตรสารสนเทศสถิติและวิทยาการข้อมูล",
        "type": "",
        "period": "คาดว่าจะสำเร็จการศึกษา เมษายน 2027",
        "bullets": [
            "ภาควิชาสถิติ",
            "โครงงานปริญญาตรี: CardiovasHora",
            "กำลังเรียนวิชา AI Prototyping",
        ],
        "tags": [],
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
            "Data Analysis",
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
        "items": [
            "Flask",
            "HTML",
            "CSS",
            "JavaScript",
            "Supabase",
            "Cloudflare",
        ],
    },
    {
        "group": "Tools",
        "items": ["VS Code", "Canva"],
    },
]
