import reflex as rx
from typing import TypedDict


class Stat(TypedDict):
    icon: str
    value: str
    label: str


class NewsArticle(TypedDict):
    id: int
    image_url: str
    category: str
    title: str
    date: str
    excerpt: str
    content: str


class Program(TypedDict):
    icon: str
    name: str
    description: str


class TopStudent(TypedDict):
    name: str
    image_url: str
    grade_label: str


class Staff(TypedDict):
    name: str
    role: str
    image_url: str


class SchoolState(rx.State):
    """The state for the high school website."""

    stats: list[Stat] = [
        {"icon": "users", "value": "+۱,۵۰۰", "label": "دانش\u200cآموز فعال"},
        {"icon": "award", "value": "+۲۰", "label": "رشته فنی و نظری"},
        {
            "icon": "briefcase",
            "value": "۹۰٪",
            "label": "اشتغال فارغ\u200cالتحصیلان فنی",
        },
        {"icon": "graduation-cap", "value": "۸۵٪", "label": "پذیرش در دانشگاه"},
    ]
    news: list[NewsArticle] = [
        {
            "id": 1,
            "image_url": "/placeholder.svg",
            "category": "فنی",
            "title": "کسب رتبه برتر در مسابقات ملی مهارت توسط هنرجویان کامپیوتر",
            "date": "۲۶ اکتبر ۲۰۲۳",
            "excerpt": "تیم رباتیک و برنامه نویسی هنرستان موفق به کسب مقام اول در رشته طراحی وب و هوش مصنوعی شدند.",
            "content": "تیم رباتیک و برنامه نویسی هنرستان موفق به کسب مقام اول در رشته طراحی وب و هوش مصنوعی در مسابقات ملی مهارت شدند. این موفقیت نتیجه ماه\u200cها تلاش و تمرین مستمر هنرجویان و راهنمایی\u200cهای دلسوزانه اساتید بود. در این مسابقات که در سطح کشوری برگزار شد، تیم ما توانست با ارائه یک پروژه نوآورانه در زمینه اینترنت اشیا، نظر داوران را به خود جلب کند.",
        },
        {
            "id": 2,
            "image_url": "/placeholder.svg",
            "category": "علمی",
            "title": "درخشش دانش آموزان رشته تجربی در المپیاد شیمی",
            "date": "۲۴ اکتبر ۲۰۲۳",
            "excerpt": "دانش آموزان پرتلاش دبیرستان با کسب سه مدال طلا و دو نقره در المپیاد شیمی کشوری، افتخاری دیگر برای مدرسه آفریدند.",
            "content": "دانش آموزان پرتلاش دبیرستان با کسب سه مدال طلا و دو نقره در المپیاد شیمی کشوری، افتخاری دیگر برای مدرسه آفریدند. این دانش\u200cآموزان با مطالعه عمیق و شرکت در کلاس\u200cهای آمادگی المپیاد، توانستند در رقابت با بهترین\u200cهای کشور، جایگاه ممتازی را کسب کنند. مدیریت مدرسه ضمن تبریک به این عزیزان و خانواده\u200cهایشان، از زحمات کادر آموزشی تقدیر و تشکر به عمل آورد.",
        },
        {
            "id": 3,
            "image_url": "/placeholder.svg",
            "category": "جامعه",
            "title": "برگزاری بازارچه کارآفرینی و خیریه",
            "date": "۲۲ اکتبر ۲۰۲۳",
            "excerpt": "با هدف حمایت از کسب و کارهای نوپا و کمک به نیازمندان، بازارچه ای با حضور فعال دانش آموزان و هنرجویان برگزار گردید.",
            "content": "با هدف حمایت از کسب و کارهای نوپا و کمک به نیازمندان، بازارچه ای با حضور فعال دانش آموزان و هنرجویان برگزار گردید. در این بازارچه، دانش\u200cآموزان محصولات دست\u200cساز خود را در زمینه\u200cهای مختلف از جمله صنایع دستی، مواد غذایی و نرم افزارهای کاربردی عرضه کردند. درآمد حاصل از این بازارچه به طور کامل به موسسات خیریه اهدا شد تا قدمی کوچک در راستای مسئولیت اجتماعی برداشته شود.",
        },
    ]
    programs: list[Program] = [
        {
            "icon": "code",
            "name": "شبکه و نرم افزار",
            "description": "آموزش تخصصی برنامه نویسی، شبکه و سخت افزار برای ورود به بازار کار.",
        },
        {
            "icon": "flask-conical",
            "name": "علوم تجربی",
            "description": "آمادگی کامل برای قبولی در رشته\u200cهای برتر پزشکی و پیراپزشکی.",
        },
        {
            "icon": "book-marked",
            "name": "علوم انسانی",
            "description": "پرورش استعدادهای ادبی، حقوقی و مدیریتی برای آینده کشور.",
        },
    ]
    top_students: list[TopStudent] = [
        {
            "name": "علی رضایی",
            "image_url": "/placeholder.svg",
            "grade_label": "نفر برتر دهم",
        },
        {
            "name": "امیر محمدی",
            "image_url": "/placeholder.svg",
            "grade_label": "نفر برتر یازدهم",
        },
        {
            "name": "محمد اکبری",
            "image_url": "/placeholder.svg",
            "grade_label": "نفر برتر دوازدهم",
        },
    ]
    management_staff: list[Staff] = [
        {
            "name": "دکتر محمد حسینی",
            "role": "مدیر مدرسه",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "مهندس علی اکبری",
            "role": "معاون اجرایی",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "آقای رضا کریمی",
            "role": "معاون آموزشی",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "مهندس رضا قاسمی",
            "role": "معاون فنی",
            "image_url": "/placeholder.svg",
        },
    ]
    teachers: list[Staff] = [
        {"name": "احمد محمودی", "role": "ریاضی", "image_url": "/placeholder.svg"},
        {"name": "سامان نوری", "role": "فیزیک", "image_url": "/placeholder.svg"},
        {"name": "پرهام کریمی", "role": "شیمی", "image_url": "/placeholder.svg"},
        {
            "name": "حمیدرضا جلالی",
            "role": "ادبیات فارسی",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "زکریا مرادی",
            "role": "زبان انگلیسی",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "کاظم عزیزی",
            "role": "برنامه نویسی وب",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "ماهان احمدی",
            "role": "شبکه های کامپیوتری",
            "image_url": "/placeholder.svg",
        },
        {"name": "علی صادقی", "role": "پایگاه داده", "image_url": "/placeholder.svg"},
        {"name": "نیما رضایی", "role": "گرافیک", "image_url": "/placeholder.svg"},
        {"name": "حسین محمدی", "role": "حسابداری", "image_url": "/placeholder.svg"},
        {"name": "فرید اکبری", "role": "زیست شناسی", "image_url": "/placeholder.svg"},
        {"name": "محمد قاسمی", "role": "تاریخ", "image_url": "/placeholder.svg"},
        {"name": "سهیل حسینی", "role": "جغرافیا", "image_url": "/placeholder.svg"},
        {"name": "رضا جعفری", "role": "فلسفه و منطق", "image_url": "/placeholder.svg"},
        {"name": "لقمان موسوی", "role": "دین و زندگی", "image_url": "/placeholder.svg"},
        {"name": "مجید نادری", "role": "عربی", "image_url": "/placeholder.svg"},
        {"name": "نوید باقری", "role": "ورزش", "image_url": "/placeholder.svg"},
        {"name": "سعید اسدی", "role": "کارآفرینی", "image_url": "/placeholder.svg"},
        {
            "name": "آرش شریفی",
            "role": "سلامت و بهداشت",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "امیرحسین عباسی",
            "role": "انسان و محیط زیست",
            "image_url": "/placeholder.svg",
        },
        {"name": "فرهاد رسولی", "role": "هنر", "image_url": "/placeholder.svg"},
        {"name": "داوود کریمی", "role": "الکترونیک", "image_url": "/placeholder.svg"},
        {
            "name": "بهرام صالحی",
            "role": "معماری داخلی",
            "image_url": "/placeholder.svg",
        },
        {
            "name": "غلامرضا حیدری",
            "role": "مکانیک خودرو",
            "image_url": "/placeholder.svg",
        },
        {"name": "رامین امینی", "role": "طراحی دوخت", "image_url": "/placeholder.svg"},
        {"name": "کیانوش بختیاری", "role": "تاسیسات", "image_url": "/placeholder.svg"},
        {"name": "مازیار زارع", "role": "انیمیشن", "image_url": "/placeholder.svg"},
        {"name": "شهریار کمالی", "role": "تربیت بدنی", "image_url": "/placeholder.svg"},
        {"name": "پیمان گودرزی", "role": "مشاوره", "image_url": "/placeholder.svg"},
        {"name": "یوسف زمانی", "role": "زمین شناسی", "image_url": "/placeholder.svg"},
    ]
    selected_article: NewsArticle | None = None
    show_login_dialog: bool = False

    @rx.event
    def toggle_login_dialog(self):
        """Toggle the login dialog visibility."""
        self.show_login_dialog = not self.show_login_dialog

    @rx.event
    def on_load(self):
        """Set the selected article based on the route parameter."""
        article_id = self.router.page.params.get("id")
        self.selected_article = None
        if article_id:
            for article in self.news:
                if str(article["id"]) == article_id:
                    self.selected_article = article
                    break