# -*- coding: utf-8 -*-
"""DexoGallery — barcha matnlar shu yerda (14 til). build.py shu faylni o'qiydi.
{E} = aloqa emaili (build.py dagi EMAIL), {name}/{tags} = rasm nomi/teglari."""

def S(*a):
    return "".join("<h2>%s</h2><p>%s</p>" % (a[i], a[i + 1]) for i in range(0, len(a), 2))

def P(*a):
    return "".join("<p>%s</p>" % x for x in a)

def A(intro, *a):
    return "<p>%s</p>" % intro + S(*a)

T = {}

# ============================ ENGLISH (asosiy til) ============================
T["en"] = dict(
    f_privacy="Privacy Policy", f_about="About", f_contact="Contact", f_blog="Blog",
    home_h1="Free HD & 4K Wallpapers and Beautiful Pictures",
    home_lead="Browse, save and download picture collections for your phone and desktop.",
    home_about_h="About DexoGallery",
    home_about=P(
        "DexoGallery is a free gallery of wallpapers and beautiful pictures: nature and landscapes, cities at night, cars, animals, food, flowers and digital art. Open any picture to see a larger preview, a short description and related pictures, then download it or save it to your pins.",
        "Use the search tab to find pictures by keyword, and the language button to switch the interface to your language. Read our blog for tips on choosing wallpapers."),
    home_all_h="All pictures",
    img_back="Back to gallery", img_download="Download picture", img_tags_h="Tags", img_related_h="More pictures",
    img_desc_tpl="“{name}” is a high-quality picture from the DexoGallery collection. It features: {tags}. You can use it as a wallpaper for your phone or desktop, download it for personal use, or save it to your pins and come back to it later.",
    privacy_title="Privacy Policy",
    privacy_html=S(
        "Information we collect",
        "DexoGallery does not require an account and does not ask for your name, email address or phone number. Your saved pins and language choice are stored only in your own browser (local storage) and are never sent to our servers. You can delete them at any time by clearing your browser data.",
        "Cookies and advertising",
        "We may show ads served by third-party vendors, including Google. Third-party vendors, including Google, use cookies to serve ads based on a user's previous visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to our site and/or other sites on the internet. You can opt out of personalized advertising by visiting Google Ads Settings (adssettings.google.com) or www.aboutads.info.",
        "Log data",
        "Like most websites, our hosting provider may automatically record technical data such as your IP address, browser type, device type, pages visited and the time of the visit. We use this data only for security, troubleshooting and anonymous statistics.",
        "Children and external links",
        "DexoGallery is not directed at children under 13 and we do not knowingly collect personal information from them. Our pages may contain links to other websites; we are not responsible for their content or privacy practices.",
        "Changes and contact",
        "We may update this policy from time to time; the latest version is always on this page. Last updated: December 2026. If you have any questions, write to us at {E}."),
    about_title="About DexoGallery",
    about_html=S(
        "What is DexoGallery?",
        "DexoGallery is a free collection of high-quality wallpapers and pictures — landscapes, cities, cars, animals, food, art and more — that you can browse, search, save to your personal pins and download for use as phone or desktop backgrounds.",
        "How our pictures are made",
        "Our pictures are selected and prepared by our small team, and some are created with the help of AI image tools. Every picture comes with a short description and tags so it is easy to find. Pictures are provided for personal use. If you believe that any picture on this site infringes your rights, please contact us at {E} and we will review and remove it promptly."),
    contact_title="Contact us",
    contact_html=S(
        "Get in touch",
        "We would love to hear from you — questions, suggestions, partnership requests or copyright notices. Email: {E}. We usually reply within 2–3 business days.",
        "Report a picture",
        "To request removal of a picture, send us the page address and a short explanation."),
    blog_title="Blog — Wallpaper Guides",
    blog_intro="Practical guides for choosing and using wallpapers.",
)

# ============================ O'ZBEKCHA ============================
T["uz"] = dict(
    f_privacy="Maxfiylik siyosati", f_about="Biz haqimizda", f_contact="Aloqa", f_blog="Blog",
    home_h1="Bepul HD va 4K oboylar hamda chiroyli rasmlar",
    home_lead="Telefon va kompyuteringiz uchun rasm to'plamlarini ko'ring, saqlang va yuklab oling.",
    home_about_h="DexoGallery haqida",
    home_about=P(
        "DexoGallery — oboylar va chiroyli rasmlarning bepul galereyasi: tabiat va manzaralar, tungi shaharlar, avtomobillar, hayvonlar, taomlar, gullar va raqamli san'at. Istalgan rasmni oching: katta ko'rinish, qisqa tavsif va o'xshash rasmlarni ko'rasiz, so'ng uni yuklab olishingiz yoki pinlaringizga saqlashingiz mumkin.",
        "Rasmlarni kalit so'z bo'yicha topish uchun qidiruv bo'limidan, interfeysni o'z tilingizga o'tkazish uchun til tugmasidan foydalaning. Oboy tanlash bo'yicha maslahatlar uchun blogimizni o'qing."),
    home_all_h="Barcha rasmlar",
    img_back="Galereyaga qaytish", img_download="Rasmni yuklab olish", img_tags_h="Teglar", img_related_h="Yana rasmlar",
    img_desc_tpl="“{name}” — DexoGallery to'plamidagi yuqori sifatli rasm. Unda quyidagilar aks etgan: {tags}. Uni telefon yoki kompyuter uchun oboy sifatida ishlatishingiz, shaxsiy maqsadlarda yuklab olishingiz yoki pinlaringizga saqlab, keyinroq qaytishingiz mumkin.",
    privacy_title="Maxfiylik siyosati",
    privacy_html=S(
        "Biz to'playdigan ma'lumotlar",
        "DexoGallery akkaunt talab qilmaydi va sizdan ism, elektron pochta yoki telefon raqamini so'ramaydi. Saqlangan pinlar va tanlangan til faqat o'zingizning brauzeringizda (local storage) saqlanadi va bizning serverlarga yuborilmaydi. Brauzer ma'lumotlarini tozalash orqali ularni istalgan vaqtda o'chirishingiz mumkin.",
        "Cookie fayllar va reklama",
        "Biz uchinchi tomon, jumladan Google taqdim etgan reklamalarni ko'rsatishimiz mumkin. Google kabi uchinchi tomon ta'minotchilari foydalanuvchining ushbu yoki boshqa saytlarga oldingi tashriflariga asoslangan reklamalarni ko'rsatish uchun cookie fayllardan foydalanadi. Google reklama cookie'lari Google va uning hamkorlariga sizga saytimizga va/yoki internetdagi boshqa saytlarga tashrifingiz asosida reklama ko'rsatish imkonini beradi. Shaxsiylashtirilgan reklamadan Google Ads Settings (adssettings.google.com) yoki www.aboutads.info orqali voz kechishingiz mumkin.",
        "Jurnal ma'lumotlari",
        "Ko'pchilik saytlar kabi, hosting provayderimiz IP manzil, brauzer va qurilma turi, ko'rilgan sahifalar va tashrif vaqti kabi texnik ma'lumotlarni avtomatik yozib borishi mumkin. Bu ma'lumotlardan faqat xavfsizlik, nosozliklarni topish va anonim statistika uchun foydalanamiz.",
        "Bolalar va tashqi havolalar",
        "DexoGallery 13 yoshgacha bo'lgan bolalarga mo'ljallanmagan va biz ulardan bila turib shaxsiy ma'lumot yig'maymiz. Sahifalarimizda boshqa saytlarga havolalar bo'lishi mumkin; ularning mazmuni va maxfiylik amaliyoti uchun javobgar emasmiz.",
        "O'zgarishlar va aloqa",
        "Ushbu siyosatni vaqti-vaqti bilan yangilashimiz mumkin; eng so'nggi versiya doim shu sahifada. Oxirgi yangilanish: 2026-yil dekabr. Savollaringiz bo'lsa, {E} manziliga yozing."),
    about_title="DexoGallery haqida",
    about_html=S(
        "DexoGallery nima?",
        "DexoGallery — yuqori sifatli oboylar va rasmlarning bepul to'plami: manzaralar, shaharlar, avtomobillar, hayvonlar, taomlar, san'at va boshqalar. Ularni ko'rish, qidirish, shaxsiy pinlaringizga saqlash va telefon yoki kompyuter foni sifatida yuklab olish mumkin.",
        "Rasmlarimiz qanday tayyorlanadi",
        "Rasmlarni kichik jamoamiz tanlaydi va tayyorlaydi, ba'zilari sun'iy intellekt vositalari yordamida yaratiladi. Har bir rasm osonroq topilishi uchun qisqa tavsif va teglar bilan beriladi. Rasmlar shaxsiy foydalanish uchun taqdim etiladi. Agar saytdagi biror rasm huquqlaringizni buzadi deb hisoblasangiz, {E} manziliga yozing — uni tezda ko'rib chiqib, olib tashlaymiz."),
    contact_title="Aloqa",
    contact_html=S(
        "Biz bilan bog'laning",
        "Savollar, takliflar, hamkorlik so'rovlari yoki mualliflik huquqi bo'yicha xabarlar uchun yozing: {E}. Odatda 2–3 ish kuni ichida javob beramiz.",
        "Rasm haqida xabar berish",
        "Rasmni olib tashlashni so'rash uchun sahifa manzilini va qisqa izohni yuboring."),
    blog_title="Blog — oboy bo'yicha qo'llanmalar",
    blog_intro="Oboylarni tanlash va ishlatish bo'yicha amaliy qo'llanmalar.",
)

# ============================ РУССКИЙ ============================
T["ru"] = dict(
    f_privacy="Политика конфиденциальности", f_about="О сайте", f_contact="Контакты", f_blog="Блог",
    home_h1="Бесплатные HD и 4K обои и красивые картинки",
    home_lead="Смотрите, сохраняйте и скачивайте подборки картинок для телефона и компьютера.",
    home_about_h="О DexoGallery",
    home_about=P(
        "DexoGallery — бесплатная галерея обоев и красивых картинок: природа и пейзажи, ночные города, автомобили, животные, еда, цветы и цифровое искусство. Откройте любую картинку, чтобы увидеть крупный просмотр, краткое описание и похожие изображения, а затем скачайте её или сохраните в свои пины.",
        "Используйте вкладку поиска, чтобы находить картинки по ключевым словам, и кнопку языка, чтобы переключить интерфейс. В блоге вы найдёте советы по выбору обоев."),
    home_all_h="Все картинки",
    img_back="Назад в галерею", img_download="Скачать картинку", img_tags_h="Теги", img_related_h="Ещё картинки",
    img_desc_tpl="«{name}» — качественное изображение из коллекции DexoGallery. На нём: {tags}. Используйте его как обои для телефона или компьютера, скачайте для личного использования или сохраните в пины, чтобы вернуться позже.",
    privacy_title="Политика конфиденциальности",
    privacy_html=S(
        "Какие данные мы собираем",
        "DexoGallery не требует регистрации и не запрашивает ваше имя, адрес электронной почты или номер телефона. Сохранённые пины и выбранный язык хранятся только в вашем браузере (local storage) и не передаются на наши серверы. Вы можете удалить их в любой момент, очистив данные браузера.",
        "Файлы cookie и реклама",
        "Мы можем показывать рекламу сторонних поставщиков, включая Google. Сторонние поставщики, в том числе Google, используют файлы cookie для показа рекламы на основе предыдущих посещений пользователем этого и других сайтов. Использование рекламных файлов cookie позволяет Google и его партнёрам показывать вам рекламу на основе ваших посещений нашего сайта и/или других сайтов в интернете. Отказаться от персонализированной рекламы можно в настройках рекламы Google (adssettings.google.com) или на сайте www.aboutads.info.",
        "Данные журналов",
        "Как и большинство сайтов, наш хостинг-провайдер может автоматически записывать технические данные: IP-адрес, тип браузера и устройства, посещённые страницы и время визита. Мы используем их только для безопасности, устранения неполадок и анонимной статистики.",
        "Дети и внешние ссылки",
        "DexoGallery не предназначен для детей младше 13 лет, и мы сознательно не собираем их персональные данные. Наши страницы могут содержать ссылки на другие сайты; мы не отвечаем за их содержание и политику конфиденциальности.",
        "Изменения и связь",
        "Мы можем время от времени обновлять эту политику; актуальная версия всегда находится на этой странице. Последнее обновление: декабрь 2026 г. По любым вопросам пишите на {E}."),
    about_title="О DexoGallery",
    about_html=S(
        "Что такое DexoGallery?",
        "DexoGallery — бесплатная коллекция качественных обоев и картинок: пейзажи, города, автомобили, животные, еда, искусство и многое другое. Их можно просматривать, искать, сохранять в личные пины и скачивать как фон для телефона или компьютера.",
        "Как создаются наши картинки",
        "Картинки отбирает и готовит наша небольшая команда, а часть из них создана с помощью инструментов ИИ. К каждой картинке прилагаются краткое описание и теги, чтобы её было легко найти. Изображения предоставляются для личного использования. Если вы считаете, что какое-либо изображение на сайте нарушает ваши права, напишите на {E} — мы быстро проверим и удалим его."),
    contact_title="Контакты",
    contact_html=S(
        "Свяжитесь с нами",
        "Пишите нам по вопросам, предложениям, сотрудничеству или по поводу авторских прав: {E}. Обычно мы отвечаем в течение 2–3 рабочих дней.",
        "Сообщить о картинке",
        "Чтобы запросить удаление изображения, пришлите адрес страницы и краткое пояснение."),
    blog_title="Блог — советы по обоям",
    blog_intro="Практические руководства по выбору и использованию обоев.",
)

# ============================ TÜRKÇE ============================
T["tr"] = dict(
    f_privacy="Gizlilik Politikası", f_about="Hakkında", f_contact="İletişim", f_blog="Blog",
    home_h1="Ücretsiz HD ve 4K Duvar Kâğıtları ve Güzel Resimler",
    home_lead="Telefonunuz ve bilgisayarınız için resim koleksiyonlarına göz atın, kaydedin ve indirin.",
    home_about_h="DexoGallery Hakkında",
    home_about=P(
        "DexoGallery; doğa ve manzaralar, gece şehirleri, arabalar, hayvanlar, yemekler, çiçekler ve dijital sanat gibi duvar kâğıtları ve güzel resimlerden oluşan ücretsiz bir galeridir. Daha büyük önizleme, kısa açıklama ve benzer resimleri görmek için herhangi bir resmi açın, ardından indirin veya pinlerinize kaydedin.",
        "Resimleri anahtar kelimeyle bulmak için arama sekmesini, arayüzü kendi dilinize çevirmek için dil düğmesini kullanın. Duvar kâğıdı seçme ipuçları için blogumuzu okuyun."),
    home_all_h="Tüm resimler",
    img_back="Galeriye dön", img_download="Resmi indir", img_tags_h="Etiketler", img_related_h="Daha fazla resim",
    img_desc_tpl="“{name}”, DexoGallery koleksiyonundan yüksek kaliteli bir resimdir. İçeriği: {tags}. Telefonunuz veya bilgisayarınız için duvar kâğıdı olarak kullanabilir, kişisel kullanım için indirebilir veya pinlerinize kaydedip daha sonra geri dönebilirsiniz.",
    privacy_title="Gizlilik Politikası",
    privacy_html=S(
        "Topladığımız bilgiler",
        "DexoGallery hesap gerektirmez; adınızı, e-posta adresinizi veya telefon numaranızı istemez. Kaydettiğiniz pinler ve dil seçiminiz yalnızca kendi tarayıcınızda (local storage) saklanır ve sunucularımıza gönderilmez. Tarayıcı verilerinizi temizleyerek bunları istediğiniz zaman silebilirsiniz.",
        "Çerezler ve reklamlar",
        "Google dahil üçüncü taraf sağlayıcıların sunduğu reklamları gösterebiliriz. Google dahil üçüncü taraf sağlayıcılar, kullanıcının bu web sitesine veya diğer web sitelerine yaptığı önceki ziyaretlere dayalı reklamlar sunmak için çerezleri kullanır. Reklam çerezlerinin kullanımı, Google ve ortaklarının sitemizi ve/veya internetteki diğer siteleri ziyaretinize dayalı reklamlar göstermesini sağlar. Kişiselleştirilmiş reklamları Google Reklam Ayarları (adssettings.google.com) veya www.aboutads.info üzerinden kapatabilirsiniz.",
        "Günlük verileri",
        "Çoğu web sitesi gibi, barındırma sağlayıcımız IP adresi, tarayıcı ve cihaz türü, ziyaret edilen sayfalar ve ziyaret zamanı gibi teknik verileri otomatik olarak kaydedebilir. Bu verileri yalnızca güvenlik, sorun giderme ve anonim istatistikler için kullanırız.",
        "Çocuklar ve harici bağlantılar",
        "DexoGallery 13 yaşın altındaki çocuklara yönelik değildir ve onlardan bilerek kişisel bilgi toplamayız. Sayfalarımız başka sitelere bağlantılar içerebilir; bu sitelerin içeriğinden ve gizlilik uygulamalarından sorumlu değiliz.",
        "Değişiklikler ve iletişim",
        "Bu politikayı zaman zaman güncelleyebiliriz; en son sürüm her zaman bu sayfadadır. Son güncelleme: Aralık 2026. Sorularınız için {E} adresine yazabilirsiniz."),
    about_title="DexoGallery Hakkında",
    about_html=S(
        "DexoGallery nedir?",
        "DexoGallery; manzaralar, şehirler, arabalar, hayvanlar, yemekler, sanat ve daha fazlasını içeren, yüksek kaliteli duvar kâğıtları ve resimlerden oluşan ücretsiz bir koleksiyondur. Göz atabilir, arayabilir, kişisel pinlerinize kaydedebilir ve telefon ya da masaüstü arka planı olarak indirebilirsiniz.",
        "Resimlerimiz nasıl hazırlanır?",
        "Resimleri küçük ekibimiz seçip hazırlar; bir kısmı yapay zekâ görsel araçlarıyla oluşturulur. Her resim, kolay bulunması için kısa bir açıklama ve etiketlerle sunulur. Resimler kişisel kullanım içindir. Sitedeki herhangi bir resmin haklarınızı ihlal ettiğini düşünüyorsanız {E} adresinden bize ulaşın; hemen inceleyip kaldıracağız."),
    contact_title="Bize ulaşın",
    contact_html=S(
        "İletişime geçin",
        "Sorularınızı, önerilerinizi, iş birliği tekliflerinizi veya telif bildirimlerinizi bekliyoruz. E-posta: {E}. Genellikle 2–3 iş günü içinde yanıt veririz.",
        "Bir resmi bildirin",
        "Bir resmin kaldırılmasını istemek için sayfa adresini ve kısa bir açıklama gönderin."),
    blog_title="Blog — Duvar Kâğıdı Rehberleri",
    blog_intro="Duvar kâğıdı seçme ve kullanma konusunda pratik rehberler.",
)

# ============================ ESPAÑOL ============================
T["es"] = dict(
    f_privacy="Política de privacidad", f_about="Acerca de", f_contact="Contacto", f_blog="Blog",
    home_h1="Fondos de pantalla HD y 4K gratis e imágenes bonitas",
    home_lead="Explora, guarda y descarga colecciones de imágenes para tu móvil y tu ordenador.",
    home_about_h="Acerca de DexoGallery",
    home_about=P(
        "DexoGallery es una galería gratuita de fondos de pantalla e imágenes bonitas: naturaleza y paisajes, ciudades de noche, coches, animales, comida, flores y arte digital. Abre cualquier imagen para ver una vista previa más grande, una breve descripción e imágenes relacionadas, y luego descárgala o guárdala en tus pines.",
        "Usa la pestaña de búsqueda para encontrar imágenes por palabra clave y el botón de idioma para cambiar la interfaz a tu idioma. Lee nuestro blog para ver consejos sobre cómo elegir fondos de pantalla."),
    home_all_h="Todas las imágenes",
    img_back="Volver a la galería", img_download="Descargar imagen", img_tags_h="Etiquetas", img_related_h="Más imágenes",
    img_desc_tpl="«{name}» es una imagen de alta calidad de la colección de DexoGallery. Incluye: {tags}. Puedes usarla como fondo de pantalla de tu móvil u ordenador, descargarla para uso personal o guardarla en tus pines para volver a ella más tarde.",
    privacy_title="Política de privacidad",
    privacy_html=S(
        "Información que recopilamos",
        "DexoGallery no requiere cuenta y no te pide tu nombre, correo electrónico ni número de teléfono. Tus pines guardados y tu idioma se almacenan solo en tu propio navegador (local storage) y nunca se envían a nuestros servidores. Puedes eliminarlos en cualquier momento borrando los datos del navegador.",
        "Cookies y publicidad",
        "Podemos mostrar anuncios servidos por terceros, incluido Google. Los proveedores externos, incluido Google, utilizan cookies para mostrar anuncios basados en las visitas anteriores de un usuario a este u otros sitios web. El uso de cookies publicitarias permite a Google y a sus socios mostrarte anuncios según tu visita a nuestro sitio y/o a otros sitios de internet. Puedes desactivar la publicidad personalizada en la Configuración de anuncios de Google (adssettings.google.com) o en www.aboutads.info.",
        "Datos de registro",
        "Como la mayoría de los sitios web, nuestro proveedor de alojamiento puede registrar automáticamente datos técnicos como tu dirección IP, tipo de navegador y dispositivo, páginas visitadas y hora de la visita. Usamos estos datos solo para seguridad, resolución de problemas y estadísticas anónimas.",
        "Menores y enlaces externos",
        "DexoGallery no está dirigido a menores de 13 años y no recopilamos a sabiendas información personal de ellos. Nuestras páginas pueden contener enlaces a otros sitios web; no somos responsables de su contenido ni de sus prácticas de privacidad.",
        "Cambios y contacto",
        "Podemos actualizar esta política de vez en cuando; la versión más reciente siempre está en esta página. Última actualización: diciembre de 2026. Si tienes preguntas, escríbenos a {E}."),
    about_title="Acerca de DexoGallery",
    about_html=S(
        "¿Qué es DexoGallery?",
        "DexoGallery es una colección gratuita de fondos de pantalla e imágenes de alta calidad —paisajes, ciudades, coches, animales, comida, arte y más— que puedes explorar, buscar, guardar en tus pines personales y descargar como fondo de tu móvil o escritorio.",
        "Cómo se hacen nuestras imágenes",
        "Nuestro pequeño equipo selecciona y prepara las imágenes, y algunas se crean con ayuda de herramientas de imagen con IA. Cada imagen incluye una breve descripción y etiquetas para encontrarla fácilmente. Las imágenes se ofrecen para uso personal. Si crees que alguna imagen de este sitio infringe tus derechos, escríbenos a {E} y la revisaremos y retiraremos con rapidez."),
    contact_title="Contacto",
    contact_html=S(
        "Ponte en contacto",
        "Nos encantará saber de ti: preguntas, sugerencias, propuestas de colaboración o avisos de derechos de autor. Correo: {E}. Solemos responder en 2–3 días laborables.",
        "Denunciar una imagen",
        "Para solicitar la retirada de una imagen, envíanos la dirección de la página y una breve explicación."),
    blog_title="Blog — Guías de fondos de pantalla",
    blog_intro="Guías prácticas para elegir y usar fondos de pantalla.",
)

# ============================ FRANÇAIS ============================
T["fr"] = dict(
    f_privacy="Politique de confidentialité", f_about="À propos", f_contact="Contact", f_blog="Blog",
    home_h1="Fonds d'écran HD et 4K gratuits et belles images",
    home_lead="Parcourez, enregistrez et téléchargez des collections d'images pour votre téléphone et votre ordinateur.",
    home_about_h="À propos de DexoGallery",
    home_about=P(
        "DexoGallery est une galerie gratuite de fonds d'écran et de belles images : nature et paysages, villes la nuit, voitures, animaux, cuisine, fleurs et art numérique. Ouvrez une image pour voir un aperçu plus grand, une courte description et des images similaires, puis téléchargez-la ou enregistrez-la dans vos épingles.",
        "Utilisez l'onglet de recherche pour trouver des images par mot-clé et le bouton de langue pour changer la langue de l'interface. Lisez notre blog pour des conseils sur le choix d'un fond d'écran."),
    home_all_h="Toutes les images",
    img_back="Retour à la galerie", img_download="Télécharger l'image", img_tags_h="Mots-clés", img_related_h="Plus d'images",
    img_desc_tpl="« {name} » est une image de haute qualité de la collection DexoGallery. Elle montre : {tags}. Vous pouvez l'utiliser comme fond d'écran pour votre téléphone ou votre ordinateur, la télécharger pour un usage personnel ou l'enregistrer dans vos épingles pour y revenir plus tard.",
    privacy_title="Politique de confidentialité",
    privacy_html=S(
        "Informations collectées",
        "DexoGallery ne nécessite pas de compte et ne vous demande ni nom, ni adresse e-mail, ni numéro de téléphone. Vos épingles enregistrées et votre langue sont conservées uniquement dans votre navigateur (local storage) et ne sont jamais envoyées à nos serveurs. Vous pouvez les supprimer à tout moment en effaçant les données de votre navigateur.",
        "Cookies et publicité",
        "Nous pouvons afficher des annonces diffusées par des fournisseurs tiers, dont Google. Les fournisseurs tiers, y compris Google, utilisent des cookies pour diffuser des annonces en fonction des visites précédentes d'un utilisateur sur ce site ou sur d'autres sites. L'utilisation de cookies publicitaires permet à Google et à ses partenaires de vous diffuser des annonces basées sur votre visite de notre site et/ou d'autres sites Internet. Vous pouvez désactiver la publicité personnalisée dans les paramètres des annonces Google (adssettings.google.com) ou sur www.aboutads.info.",
        "Données de journal",
        "Comme la plupart des sites, notre hébergeur peut enregistrer automatiquement des données techniques telles que votre adresse IP, le type de navigateur et d'appareil, les pages consultées et l'heure de la visite. Nous utilisons ces données uniquement pour la sécurité, le dépannage et des statistiques anonymes.",
        "Enfants et liens externes",
        "DexoGallery ne s'adresse pas aux enfants de moins de 13 ans et nous ne collectons pas sciemment d'informations personnelles les concernant. Nos pages peuvent contenir des liens vers d'autres sites ; nous ne sommes pas responsables de leur contenu ni de leurs pratiques de confidentialité.",
        "Modifications et contact",
        "Nous pouvons mettre à jour cette politique de temps à autre ; la dernière version se trouve toujours sur cette page. Dernière mise à jour : décembre 2026. Pour toute question, écrivez-nous à {E}."),
    about_title="À propos de DexoGallery",
    about_html=S(
        "Qu'est-ce que DexoGallery ?",
        "DexoGallery est une collection gratuite de fonds d'écran et d'images de haute qualité — paysages, villes, voitures, animaux, cuisine, art et plus encore — que vous pouvez parcourir, rechercher, enregistrer dans vos épingles personnelles et télécharger comme arrière-plan de téléphone ou de bureau.",
        "Comment nos images sont réalisées",
        "Nos images sont sélectionnées et préparées par notre petite équipe, et certaines sont créées à l'aide d'outils d'image IA. Chaque image est accompagnée d'une courte description et de mots-clés pour être facile à trouver. Les images sont fournies pour un usage personnel. Si vous pensez qu'une image du site porte atteinte à vos droits, contactez-nous à {E} : nous l'examinerons et la retirerons rapidement."),
    contact_title="Nous contacter",
    contact_html=S(
        "Contactez-nous",
        "Nous serons ravis de vous lire : questions, suggestions, propositions de partenariat ou notifications de droit d'auteur. E-mail : {E}. Nous répondons généralement sous 2 à 3 jours ouvrés.",
        "Signaler une image",
        "Pour demander le retrait d'une image, envoyez-nous l'adresse de la page et une brève explication."),
    blog_title="Blog — Guides des fonds d'écran",
    blog_intro="Des guides pratiques pour choisir et utiliser des fonds d'écran.",
)

# ============================ DEUTSCH ============================
T["de"] = dict(
    f_privacy="Datenschutz", f_about="Über uns", f_contact="Kontakt", f_blog="Blog",
    home_h1="Kostenlose HD- und 4K-Hintergrundbilder und schöne Bilder",
    home_lead="Stöbere in Bildersammlungen für dein Smartphone und deinen Computer, speichere und lade sie herunter.",
    home_about_h="Über DexoGallery",
    home_about=P(
        "DexoGallery ist eine kostenlose Galerie mit Hintergrundbildern und schönen Bildern: Natur und Landschaften, Städte bei Nacht, Autos, Tiere, Essen, Blumen und digitale Kunst. Öffne ein Bild, um eine größere Vorschau, eine kurze Beschreibung und ähnliche Bilder zu sehen, und lade es dann herunter oder speichere es in deinen Pins.",
        "Nutze den Suchbereich, um Bilder per Stichwort zu finden, und die Sprachtaste, um die Oberfläche in deine Sprache umzustellen. In unserem Blog findest du Tipps zur Wahl von Hintergrundbildern."),
    home_all_h="Alle Bilder",
    img_back="Zurück zur Galerie", img_download="Bild herunterladen", img_tags_h="Tags", img_related_h="Weitere Bilder",
    img_desc_tpl="„{name}“ ist ein hochwertiges Bild aus der DexoGallery-Sammlung. Zu sehen ist: {tags}. Du kannst es als Hintergrundbild für dein Smartphone oder deinen Computer verwenden, für den privaten Gebrauch herunterladen oder in deinen Pins speichern und später wiederfinden.",
    privacy_title="Datenschutzerklärung",
    privacy_html=S(
        "Welche Daten wir erheben",
        "DexoGallery erfordert kein Konto und fragt weder nach deinem Namen noch nach deiner E-Mail-Adresse oder Telefonnummer. Deine gespeicherten Pins und deine Sprachauswahl werden nur in deinem eigenen Browser (Local Storage) gespeichert und nie an unsere Server gesendet. Du kannst sie jederzeit löschen, indem du deine Browserdaten löschst.",
        "Cookies und Werbung",
        "Wir können Anzeigen von Drittanbietern, einschließlich Google, einblenden. Drittanbieter, einschließlich Google, verwenden Cookies, um Anzeigen auf Grundlage früherer Besuche eines Nutzers auf dieser oder anderen Websites auszuliefern. Durch die Verwendung von Werbe-Cookies können Google und seine Partner Anzeigen auf Grundlage deines Besuchs auf unserer Website und/oder anderen Websites im Internet schalten. Personalisierte Werbung kannst du in den Google-Anzeigeneinstellungen (adssettings.google.com) oder unter www.aboutads.info deaktivieren.",
        "Protokolldaten",
        "Wie die meisten Websites kann unser Hosting-Anbieter technische Daten wie IP-Adresse, Browser- und Gerätetyp, besuchte Seiten und Zeitpunkt des Besuchs automatisch erfassen. Wir verwenden diese Daten nur für Sicherheit, Fehlerbehebung und anonyme Statistiken.",
        "Kinder und externe Links",
        "DexoGallery richtet sich nicht an Kinder unter 13 Jahren, und wir erheben nicht wissentlich personenbezogene Daten von ihnen. Unsere Seiten können Links zu anderen Websites enthalten; für deren Inhalte und Datenschutzpraktiken sind wir nicht verantwortlich.",
        "Änderungen und Kontakt",
        "Wir können diese Erklärung von Zeit zu Zeit aktualisieren; die aktuelle Fassung findest du immer auf dieser Seite. Zuletzt aktualisiert: Dezember 2026. Bei Fragen schreibe uns an {E}."),
    about_title="Über DexoGallery",
    about_html=S(
        "Was ist DexoGallery?",
        "DexoGallery ist eine kostenlose Sammlung hochwertiger Hintergrundbilder und Bilder – Landschaften, Städte, Autos, Tiere, Essen, Kunst und mehr –, die du durchstöbern, durchsuchen, in deinen persönlichen Pins speichern und als Hintergrund für Smartphone oder Desktop herunterladen kannst.",
        "Wie unsere Bilder entstehen",
        "Unsere Bilder werden von unserem kleinen Team ausgewählt und aufbereitet, einige entstehen mit Hilfe von KI-Bildtools. Zu jedem Bild gibt es eine kurze Beschreibung und Tags, damit es leicht zu finden ist. Die Bilder sind für den privaten Gebrauch gedacht. Wenn du glaubst, dass ein Bild auf dieser Seite deine Rechte verletzt, schreibe uns an {E}; wir prüfen und entfernen es umgehend."),
    contact_title="Kontakt",
    contact_html=S(
        "Schreib uns",
        "Wir freuen uns über Fragen, Vorschläge, Kooperationsanfragen oder Urheberrechtshinweise. E-Mail: {E}. Wir antworten in der Regel innerhalb von 2–3 Werktagen.",
        "Ein Bild melden",
        "Um die Entfernung eines Bildes zu beantragen, sende uns die Seitenadresse und eine kurze Begründung."),
    blog_title="Blog — Hintergrundbild-Ratgeber",
    blog_intro="Praktische Ratgeber zur Auswahl und Nutzung von Hintergrundbildern.",
)

# ============================ ITALIANO ============================
T["it"] = dict(
    f_privacy="Informativa sulla privacy", f_about="Chi siamo", f_contact="Contatti", f_blog="Blog",
    home_h1="Sfondi HD e 4K gratuiti e belle immagini",
    home_lead="Sfoglia, salva e scarica raccolte di immagini per il tuo telefono e il tuo computer.",
    home_about_h="Informazioni su DexoGallery",
    home_about=P(
        "DexoGallery è una galleria gratuita di sfondi e belle immagini: natura e paesaggi, città di notte, auto, animali, cibo, fiori e arte digitale. Apri un'immagine per vedere un'anteprima più grande, una breve descrizione e immagini correlate, poi scaricala o salvala nei tuoi pin.",
        "Usa la scheda di ricerca per trovare immagini per parola chiave e il pulsante della lingua per cambiare la lingua dell'interfaccia. Leggi il nostro blog per consigli su come scegliere gli sfondi."),
    home_all_h="Tutte le immagini",
    img_back="Torna alla galleria", img_download="Scarica l'immagine", img_tags_h="Tag", img_related_h="Altre immagini",
    img_desc_tpl="«{name}» è un'immagine di alta qualità della collezione DexoGallery. Mostra: {tags}. Puoi usarla come sfondo per il telefono o il computer, scaricarla per uso personale oppure salvarla nei tuoi pin per ritrovarla più tardi.",
    privacy_title="Informativa sulla privacy",
    privacy_html=S(
        "Informazioni che raccogliamo",
        "DexoGallery non richiede un account e non ti chiede nome, indirizzo email o numero di telefono. I pin salvati e la lingua scelta sono memorizzati solo nel tuo browser (local storage) e non vengono mai inviati ai nostri server. Puoi eliminarli in qualsiasi momento cancellando i dati del browser.",
        "Cookie e pubblicità",
        "Possiamo mostrare annunci forniti da terze parti, tra cui Google. I fornitori terzi, tra cui Google, utilizzano i cookie per pubblicare annunci in base alle visite precedenti di un utente a questo o ad altri siti web. L'uso dei cookie pubblicitari consente a Google e ai suoi partner di mostrarti annunci in base alla tua visita al nostro sito e/o ad altri siti su Internet. Puoi disattivare la pubblicità personalizzata nelle Impostazioni annunci di Google (adssettings.google.com) o su www.aboutads.info.",
        "Dati di log",
        "Come la maggior parte dei siti, il nostro provider di hosting può registrare automaticamente dati tecnici come indirizzo IP, tipo di browser e dispositivo, pagine visitate e orario della visita. Usiamo questi dati solo per sicurezza, risoluzione dei problemi e statistiche anonime.",
        "Minori e link esterni",
        "DexoGallery non è rivolto ai minori di 13 anni e non raccogliamo consapevolmente informazioni personali da loro. Le nostre pagine possono contenere link ad altri siti; non siamo responsabili dei loro contenuti né delle loro pratiche sulla privacy.",
        "Modifiche e contatti",
        "Potremmo aggiornare questa informativa di tanto in tanto; la versione più recente è sempre su questa pagina. Ultimo aggiornamento: dicembre 2026. Per qualsiasi domanda scrivici a {E}."),
    about_title="Informazioni su DexoGallery",
    about_html=S(
        "Che cos'è DexoGallery?",
        "DexoGallery è una raccolta gratuita di sfondi e immagini di alta qualità — paesaggi, città, auto, animali, cibo, arte e altro — che puoi sfogliare, cercare, salvare nei tuoi pin personali e scaricare come sfondo per telefono o desktop.",
        "Come vengono realizzate le nostre immagini",
        "Le immagini sono selezionate e preparate dal nostro piccolo team e alcune sono create con l'aiuto di strumenti di immagini basati sull'IA. Ogni immagine ha una breve descrizione e dei tag per trovarla facilmente. Le immagini sono fornite per uso personale. Se ritieni che un'immagine di questo sito violi i tuoi diritti, scrivici a {E} e la esamineremo e rimuoveremo rapidamente."),
    contact_title="Contattaci",
    contact_html=S(
        "Mettiti in contatto",
        "Ci fa piacere sentirti: domande, suggerimenti, proposte di collaborazione o segnalazioni di copyright. Email: {E}. Di solito rispondiamo entro 2–3 giorni lavorativi.",
        "Segnala un'immagine",
        "Per richiedere la rimozione di un'immagine, inviaci l'indirizzo della pagina e una breve spiegazione."),
    blog_title="Blog — Guide agli sfondi",
    blog_intro="Guide pratiche per scegliere e usare gli sfondi.",
)

# ============================ PORTUGUÊS ============================
T["pt"] = dict(
    f_privacy="Política de Privacidade", f_about="Sobre", f_contact="Contato", f_blog="Blog",
    home_h1="Papéis de parede HD e 4K grátis e imagens bonitas",
    home_lead="Explore, salve e baixe coleções de imagens para o seu celular e computador.",
    home_about_h="Sobre o DexoGallery",
    home_about=P(
        "O DexoGallery é uma galeria gratuita de papéis de parede e imagens bonitas: natureza e paisagens, cidades à noite, carros, animais, comida, flores e arte digital. Abra qualquer imagem para ver uma pré-visualização maior, uma breve descrição e imagens relacionadas, e depois baixe-a ou salve-a nos seus pins.",
        "Use a aba de busca para encontrar imagens por palavra-chave e o botão de idioma para mudar a interface para o seu idioma. Leia o nosso blog para ver dicas de como escolher papéis de parede."),
    home_all_h="Todas as imagens",
    img_back="Voltar à galeria", img_download="Baixar imagem", img_tags_h="Tags", img_related_h="Mais imagens",
    img_desc_tpl="“{name}” é uma imagem de alta qualidade da coleção DexoGallery. Ela mostra: {tags}. Você pode usá-la como papel de parede no celular ou no computador, baixá-la para uso pessoal ou salvá-la nos seus pins para voltar a ela mais tarde.",
    privacy_title="Política de Privacidade",
    privacy_html=S(
        "Informações que coletamos",
        "O DexoGallery não exige conta e não pede seu nome, e-mail ou número de telefone. Seus pins salvos e o idioma escolhido ficam armazenados apenas no seu navegador (local storage) e nunca são enviados aos nossos servidores. Você pode excluí-los a qualquer momento limpando os dados do navegador.",
        "Cookies e publicidade",
        "Podemos exibir anúncios veiculados por terceiros, incluindo o Google. Fornecedores terceirizados, incluindo o Google, usam cookies para veicular anúncios com base nas visitas anteriores de um usuário a este ou a outros sites. O uso de cookies de publicidade permite que o Google e seus parceiros exibam anúncios com base na sua visita ao nosso site e/ou a outros sites na internet. Você pode desativar a publicidade personalizada nas Configurações de anúncios do Google (adssettings.google.com) ou em www.aboutads.info.",
        "Dados de registro",
        "Como a maioria dos sites, nosso provedor de hospedagem pode registrar automaticamente dados técnicos, como endereço IP, tipo de navegador e dispositivo, páginas visitadas e horário da visita. Usamos esses dados apenas para segurança, solução de problemas e estatísticas anônimas.",
        "Crianças e links externos",
        "O DexoGallery não é direcionado a crianças menores de 13 anos e não coletamos intencionalmente informações pessoais delas. Nossas páginas podem conter links para outros sites; não somos responsáveis pelo conteúdo nem pelas práticas de privacidade deles.",
        "Alterações e contato",
        "Podemos atualizar esta política de tempos em tempos; a versão mais recente está sempre nesta página. Última atualização: dezembro de 2026. Em caso de dúvidas, escreva para {E}."),
    about_title="Sobre o DexoGallery",
    about_html=S(
        "O que é o DexoGallery?",
        "O DexoGallery é uma coleção gratuita de papéis de parede e imagens de alta qualidade — paisagens, cidades, carros, animais, comida, arte e muito mais — que você pode explorar, pesquisar, salvar nos seus pins pessoais e baixar como plano de fundo do celular ou do computador.",
        "Como nossas imagens são feitas",
        "As imagens são selecionadas e preparadas pela nossa pequena equipe, e algumas são criadas com ajuda de ferramentas de imagem com IA. Cada imagem tem uma breve descrição e tags para ser fácil de encontrar. As imagens são fornecidas para uso pessoal. Se você acredita que alguma imagem deste site viola seus direitos, escreva para {E} e vamos analisá-la e removê-la rapidamente."),
    contact_title="Fale conosco",
    contact_html=S(
        "Entre em contato",
        "Adoraríamos ouvir você: dúvidas, sugestões, propostas de parceria ou avisos de direitos autorais. E-mail: {E}. Normalmente respondemos em 2 a 3 dias úteis.",
        "Denunciar uma imagem",
        "Para solicitar a remoção de uma imagem, envie o endereço da página e uma breve explicação."),
    blog_title="Blog — Guias de papéis de parede",
    blog_intro="Guias práticos para escolher e usar papéis de parede.",
)

# ============================ العربية ============================
T["ar"] = dict(
    f_privacy="سياسة الخصوصية", f_about="من نحن", f_contact="اتصل بنا", f_blog="المدونة",
    home_h1="خلفيات HD و4K مجانية وصور جميلة",
    home_lead="تصفّح مجموعات الصور واحفظها وحمّلها لهاتفك وحاسوبك.",
    home_about_h="عن DexoGallery",
    home_about=P(
        "DexoGallery معرض مجاني للخلفيات والصور الجميلة: الطبيعة والمناظر الطبيعية، المدن ليلًا، السيارات، الحيوانات، الطعام، الزهور والفن الرقمي. افتح أي صورة لترى معاينة أكبر ووصفًا قصيرًا وصورًا مشابهة، ثم حمّلها أو احفظها في دبابيسك.",
        "استخدم تبويب البحث للعثور على الصور بالكلمات المفتاحية، وزر اللغة لتغيير لغة الواجهة. اقرأ مدونتنا لتجد نصائح حول اختيار الخلفيات."),
    home_all_h="جميع الصور",
    img_back="العودة إلى المعرض", img_download="تحميل الصورة", img_tags_h="الوسوم", img_related_h="المزيد من الصور",
    img_desc_tpl="«{name}» صورة عالية الجودة من مجموعة DexoGallery. تظهر فيها: {tags}. يمكنك استخدامها خلفية لهاتفك أو حاسوبك، أو تحميلها للاستخدام الشخصي، أو حفظها في دبابيسك للعودة إليها لاحقًا.",
    privacy_title="سياسة الخصوصية",
    privacy_html=S(
        "المعلومات التي نجمعها",
        "لا يتطلب DexoGallery إنشاء حساب ولا يطلب اسمك أو بريدك الإلكتروني أو رقم هاتفك. تُخزَّن الدبابيس المحفوظة واللغة التي اخترتها في متصفحك فقط (local storage) ولا تُرسل إلى خوادمنا أبدًا. يمكنك حذفها في أي وقت بمسح بيانات المتصفح.",
        "ملفات تعريف الارتباط والإعلانات",
        "قد نعرض إعلانات يقدمها أطراف ثالثة، بما فيها Google. يستخدم موردو الجهات الخارجية، ومنهم Google، ملفات تعريف الارتباط لعرض إعلانات بناءً على زيارات المستخدم السابقة لهذا الموقع أو مواقع أخرى. يتيح استخدام ملفات تعريف الارتباط الإعلانية لـ Google وشركائها عرض إعلانات عليك بناءً على زيارتك لموقعنا و/أو مواقع أخرى على الإنترنت. يمكنك إلغاء الاشتراك في الإعلانات المخصّصة من خلال إعدادات إعلانات Google (adssettings.google.com) أو www.aboutads.info.",
        "بيانات السجل",
        "كمعظم المواقع، قد يسجّل مزوّد الاستضافة لدينا تلقائيًا بيانات تقنية مثل عنوان IP ونوع المتصفح والجهاز والصفحات التي تمت زيارتها ووقت الزيارة. نستخدم هذه البيانات فقط للأمان وإصلاح الأخطاء والإحصاءات المجهولة.",
        "الأطفال والروابط الخارجية",
        "DexoGallery غير موجّه للأطفال دون سن 13 عامًا، ولا نجمع عمدًا معلومات شخصية منهم. قد تحتوي صفحاتنا على روابط لمواقع أخرى؛ ولا نتحمل مسؤولية محتواها أو ممارسات الخصوصية فيها.",
        "التغييرات والتواصل",
        "قد نحدّث هذه السياسة من وقت لآخر؛ وتجد أحدث نسخة دائمًا في هذه الصفحة. آخر تحديث: ديسمبر 2026. لأي استفسار راسلنا على {E}."),
    about_title="عن DexoGallery",
    about_html=S(
        "ما هو DexoGallery؟",
        "DexoGallery مجموعة مجانية من الخلفيات والصور عالية الجودة — مناظر طبيعية ومدن وسيارات وحيوانات وطعام وفن وغير ذلك — يمكنك تصفحها والبحث فيها وحفظها في دبابيسك الشخصية وتحميلها لاستخدامها خلفية للهاتف أو سطح المكتب.",
        "كيف نُعدّ صورنا",
        "يختار فريقنا الصغير الصور ويجهزها، ويُنشأ بعضها بمساعدة أدوات الصور بالذكاء الاصطناعي. تأتي كل صورة بوصف قصير ووسوم ليسهل العثور عليها. الصور مقدّمة للاستخدام الشخصي. إذا كنت ترى أن أي صورة على هذا الموقع تنتهك حقوقك، فراسلنا على {E} وسنراجعها ونزيلها بسرعة."),
    contact_title="اتصل بنا",
    contact_html=S(
        "تواصل معنا",
        "يسعدنا سماع رأيك: أسئلة أو اقتراحات أو طلبات شراكة أو إشعارات حقوق النشر. البريد الإلكتروني: {E}. نرد عادةً خلال 2–3 أيام عمل.",
        "الإبلاغ عن صورة",
        "لطلب إزالة صورة، أرسل لنا عنوان الصفحة مع شرح موجز."),
    blog_title="المدونة — أدلة الخلفيات",
    blog_intro="أدلة عملية لاختيار الخلفيات واستخدامها.",
)

# ============================ हिन्दी ============================
T["hi"] = dict(
    f_privacy="गोपनीयता नीति", f_about="हमारे बारे में", f_contact="संपर्क", f_blog="ब्लॉग",
    home_h1="मुफ़्त HD और 4K वॉलपेपर और सुंदर तस्वीरें",
    home_lead="अपने फ़ोन और कंप्यूटर के लिए तस्वीरों के संग्रह देखें, सेव करें और डाउनलोड करें।",
    home_about_h="DexoGallery के बारे में",
    home_about=P(
        "DexoGallery वॉलपेपर और सुंदर तस्वीरों की एक मुफ़्त गैलरी है: प्रकृति और दृश्य, रात के शहर, कारें, जानवर, खाना, फूल और डिजिटल कला। बड़ा प्रीव्यू, छोटा विवरण और मिलती-जुलती तस्वीरें देखने के लिए कोई भी तस्वीर खोलें, फिर उसे डाउनलोड करें या अपने पिन में सेव करें।",
        "कीवर्ड से तस्वीरें खोजने के लिए सर्च टैब और इंटरफ़ेस की भाषा बदलने के लिए भाषा बटन का उपयोग करें। वॉलपेपर चुनने के सुझावों के लिए हमारा ब्लॉग पढ़ें।"),
    home_all_h="सभी तस्वीरें",
    img_back="गैलरी में वापस जाएँ", img_download="तस्वीर डाउनलोड करें", img_tags_h="टैग", img_related_h="और तस्वीरें",
    img_desc_tpl="“{name}” DexoGallery संग्रह की एक उच्च गुणवत्ता वाली तस्वीर है। इसमें दिखता है: {tags}। आप इसे अपने फ़ोन या कंप्यूटर के वॉलपेपर के रूप में इस्तेमाल कर सकते हैं, निजी उपयोग के लिए डाउनलोड कर सकते हैं, या अपने पिन में सेव करके बाद में दोबारा देख सकते हैं।",
    privacy_title="गोपनीयता नीति",
    privacy_html=S(
        "हम कौन-सी जानकारी एकत्र करते हैं",
        "DexoGallery के लिए खाता ज़रूरी नहीं है और यह आपका नाम, ईमेल पता या फ़ोन नंबर नहीं माँगता। आपके सेव किए गए पिन और चुनी हुई भाषा केवल आपके अपने ब्राउज़र (local storage) में रहते हैं और हमारे सर्वर पर कभी नहीं भेजे जाते। ब्राउज़र डेटा साफ़ करके आप इन्हें कभी भी हटा सकते हैं।",
        "कुकीज़ और विज्ञापन",
        "हम Google सहित तृतीय-पक्ष विक्रेताओं द्वारा दिए गए विज्ञापन दिखा सकते हैं। Google सहित तृतीय-पक्ष विक्रेता, किसी उपयोगकर्ता की इस या अन्य वेबसाइटों पर पिछली विज़िट के आधार पर विज्ञापन दिखाने के लिए कुकीज़ का उपयोग करते हैं। विज्ञापन कुकीज़ के उपयोग से Google और उसके भागीदार हमारी साइट और/या इंटरनेट पर अन्य साइटों पर आपकी विज़िट के आधार पर आपको विज्ञापन दिखा सकते हैं। आप Google विज्ञापन सेटिंग (adssettings.google.com) या www.aboutads.info पर जाकर वैयक्तिकृत विज्ञापनों से बाहर निकल सकते हैं।",
        "लॉग डेटा",
        "अधिकांश वेबसाइटों की तरह, हमारा होस्टिंग प्रदाता आपका IP पता, ब्राउज़र और डिवाइस का प्रकार, देखे गए पेज और विज़िट का समय जैसा तकनीकी डेटा अपने आप दर्ज कर सकता है। हम इस डेटा का उपयोग केवल सुरक्षा, समस्या-निवारण और गुमनाम आँकड़ों के लिए करते हैं।",
        "बच्चे और बाहरी लिंक",
        "DexoGallery 13 वर्ष से कम उम्र के बच्चों के लिए नहीं है और हम जानबूझकर उनसे व्यक्तिगत जानकारी एकत्र नहीं करते। हमारे पेजों में अन्य वेबसाइटों के लिंक हो सकते हैं; उनकी सामग्री या गोपनीयता प्रथाओं के लिए हम ज़िम्मेदार नहीं हैं।",
        "बदलाव और संपर्क",
        "हम समय-समय पर इस नीति को अपडेट कर सकते हैं; नवीनतम संस्करण हमेशा इसी पेज पर रहेगा। अंतिम अपडेट: दिसंबर 2026। कोई सवाल हो तो हमें {E} पर लिखें।"),
    about_title="DexoGallery के बारे में",
    about_html=S(
        "DexoGallery क्या है?",
        "DexoGallery उच्च गुणवत्ता वाले वॉलपेपर और तस्वीरों का मुफ़्त संग्रह है — दृश्य, शहर, कारें, जानवर, खाना, कला और बहुत कुछ — जिसे आप देख सकते हैं, खोज सकते हैं, अपने निजी पिन में सेव कर सकते हैं और फ़ोन या डेस्कटॉप की बैकग्राउंड के लिए डाउनलोड कर सकते हैं।",
        "हमारी तस्वीरें कैसे बनती हैं",
        "हमारी छोटी टीम तस्वीरें चुनती और तैयार करती है, और कुछ तस्वीरें AI इमेज टूल की मदद से बनाई जाती हैं। हर तस्वीर के साथ छोटा विवरण और टैग होते हैं ताकि उसे आसानी से खोजा जा सके। तस्वीरें निजी उपयोग के लिए हैं। यदि आपको लगता है कि इस साइट की कोई तस्वीर आपके अधिकारों का उल्लंघन करती है, तो हमें {E} पर लिखें; हम उसकी तुरंत समीक्षा करके उसे हटा देंगे।"),
    contact_title="संपर्क करें",
    contact_html=S(
        "हमसे जुड़ें",
        "हमें आपके सवाल, सुझाव, साझेदारी के अनुरोध या कॉपीराइट सूचनाएँ जानकर खुशी होगी। ईमेल: {E}। हम आमतौर पर 2–3 कार्य दिवसों में जवाब देते हैं।",
        "किसी तस्वीर की रिपोर्ट करें",
        "किसी तस्वीर को हटवाने के लिए हमें पेज का पता और एक संक्षिप्त स्पष्टीकरण भेजें।"),
    blog_title="ब्लॉग — वॉलपेपर गाइड",
    blog_intro="वॉलपेपर चुनने और उपयोग करने के लिए व्यावहारिक गाइड।",
)

# ============================ 中文 ============================
T["zh"] = dict(
    f_privacy="隐私政策", f_about="关于我们", f_contact="联系我们", f_blog="博客",
    home_h1="免费 HD 和 4K 壁纸与精美图片",
    home_lead="浏览、收藏并下载适用于手机和电脑的图片合集。",
    home_about_h="关于 DexoGallery",
    home_about=P(
        "DexoGallery 是一个免费的壁纸和精美图片图库，涵盖自然风光、夜景城市、汽车、动物、美食、花卉和数字艺术。打开任意图片即可查看大图预览、简短说明和相关图片，然后下载或保存到你的收藏中。",
        "使用搜索标签页按关键词查找图片，使用语言按钮切换界面语言。想了解如何挑选壁纸，请阅读我们的博客。"),
    home_all_h="全部图片",
    img_back="返回图库", img_download="下载图片", img_tags_h="标签", img_related_h="更多图片",
    img_desc_tpl="“{name}”是 DexoGallery 图库中的一张高质量图片，画面包含：{tags}。你可以将它用作手机或电脑壁纸，下载后供个人使用，也可以保存到收藏中以便日后再看。",
    privacy_title="隐私政策",
    privacy_html=S(
        "我们收集的信息",
        "DexoGallery 无需注册账号，也不会要求你提供姓名、电子邮箱或电话号码。你保存的图片和所选语言仅存储在你自己的浏览器中（local storage），不会发送到我们的服务器。你可以随时通过清除浏览器数据将其删除。",
        "Cookie 与广告",
        "我们可能展示由第三方（包括 Google）提供的广告。包括 Google 在内的第三方供应商会使用 Cookie，根据用户之前访问本网站或其他网站的记录投放广告。广告 Cookie 使 Google 及其合作伙伴能够根据你对本站和/或互联网上其他网站的访问向你展示广告。你可以通过 Google 广告设置（adssettings.google.com）或 www.aboutads.info 选择停用个性化广告。",
        "日志数据",
        "与大多数网站一样，我们的托管服务商可能会自动记录 IP 地址、浏览器和设备类型、访问的页面以及访问时间等技术数据。我们仅将这些数据用于安全、故障排查和匿名统计。",
        "儿童与外部链接",
        "DexoGallery 不面向 13 岁以下儿童，我们也不会故意收集他们的个人信息。我们的页面可能包含指向其他网站的链接；我们对这些网站的内容或隐私做法不承担责任。",
        "变更与联系",
        "我们可能会不时更新本政策，最新版本始终发布在此页面。最后更新：2026 年 12 月。如有任何问题，请发送邮件至 {E}。"),
    about_title="关于 DexoGallery",
    about_html=S(
        "DexoGallery 是什么？",
        "DexoGallery 是一个免费的高质量壁纸和图片合集，包括风景、城市、汽车、动物、美食、艺术等。你可以浏览、搜索、保存到个人收藏，并下载用作手机或桌面背景。",
        "我们的图片如何制作",
        "图片由我们的小团队挑选和处理，其中一部分借助 AI 图像工具创作。每张图片都配有简短说明和标签，方便查找。图片仅供个人使用。如果你认为本站的某张图片侵犯了你的权利，请发送邮件至 {E}，我们会尽快审核并移除。"),
    contact_title="联系我们",
    contact_html=S(
        "与我们联系",
        "欢迎提出问题、建议、合作意向或版权通知。邮箱：{E}。我们通常会在 2–3 个工作日内回复。",
        "举报图片",
        "如需申请移除某张图片，请将页面地址和简要说明发送给我们。"),
    blog_title="博客 — 壁纸指南",
    blog_intro="挑选和使用壁纸的实用指南。",
)

# ============================ 日本語 ============================
T["ja"] = dict(
    f_privacy="プライバシーポリシー", f_about="サイトについて", f_contact="お問い合わせ", f_blog="ブログ",
    home_h1="無料のHD・4K壁紙と美しい写真",
    home_lead="スマートフォンやパソコン向けの画像コレクションを閲覧・保存・ダウンロードできます。",
    home_about_h="DexoGalleryについて",
    home_about=P(
        "DexoGalleryは、自然や風景、夜の街、車、動物、料理、花、デジタルアートなどの壁紙と美しい画像を集めた無料ギャラリーです。画像を開くと、大きなプレビュー、短い説明、関連画像が表示され、ダウンロードしたりピンに保存したりできます。",
        "検索タブでキーワードから画像を探し、言語ボタンで表示言語を切り替えられます。壁紙の選び方のヒントはブログをご覧ください。"),
    home_all_h="すべての画像",
    img_back="ギャラリーに戻る", img_download="画像をダウンロード", img_tags_h="タグ", img_related_h="その他の画像",
    img_desc_tpl="「{name}」はDexoGalleryコレクションの高品質な画像です。内容：{tags}。スマートフォンやパソコンの壁紙として使ったり、個人利用のためにダウンロードしたり、ピンに保存して後で見返したりできます。",
    privacy_title="プライバシーポリシー",
    privacy_html=S(
        "収集する情報",
        "DexoGalleryはアカウント登録が不要で、お名前、メールアドレス、電話番号の入力を求めません。保存したピンと選択した言語は、お使いのブラウザ内（local storage）にのみ保存され、当社のサーバーには送信されません。ブラウザのデータを消去すれば、いつでも削除できます。",
        "Cookieと広告",
        "当サイトでは、Googleを含む第三者配信事業者による広告を表示する場合があります。Googleを含む第三者配信事業者は、ユーザーが過去に当サイトや他のサイトにアクセスした際の情報に基づいて広告を配信するためにCookieを使用します。広告Cookieの使用により、Googleおよびそのパートナーはユーザーによる当サイトや他のサイトへのアクセス情報に基づいて広告を配信できます。パーソナライズ広告は、Google広告設定（adssettings.google.com）またはwww.aboutads.infoで無効にできます。",
        "ログデータ",
        "多くのウェブサイトと同様に、ホスティング事業者がIPアドレス、ブラウザやデバイスの種類、閲覧ページ、アクセス日時などの技術的データを自動的に記録する場合があります。これらのデータは、セキュリティ、不具合の調査、匿名の統計のためにのみ使用します。",
        "お子様と外部リンク",
        "DexoGalleryは13歳未満のお子様を対象としておらず、意図的に個人情報を収集することはありません。当サイトには他のサイトへのリンクが含まれる場合がありますが、それらの内容やプライバシーの取り扱いについて責任を負いません。",
        "変更とお問い合わせ",
        "本ポリシーは随時更新される場合があり、最新版は常にこのページに掲載します。最終更新：2026年12月。ご質問は {E} までご連絡ください。"),
    about_title="DexoGalleryについて",
    about_html=S(
        "DexoGalleryとは？",
        "DexoGalleryは、風景、街、車、動物、料理、アートなどの高品質な壁紙と画像を集めた無料コレクションです。閲覧、検索、個人用ピンへの保存、スマートフォンやデスクトップの背景としてのダウンロードができます。",
        "画像の作成方法",
        "画像は少人数のチームが選定・調整しており、一部はAI画像ツールの助けを借りて作成されています。すべての画像に、探しやすいよう短い説明とタグが付いています。画像は個人利用向けに提供されています。当サイトの画像があなたの権利を侵害していると思われる場合は、{E} までご連絡ください。速やかに確認し、削除します。"),
    contact_title="お問い合わせ",
    contact_html=S(
        "ご連絡ください",
        "ご質問、ご提案、提携のご相談、著作権に関するご連絡をお待ちしています。メール：{E}。通常、2〜3営業日以内に返信します。",
        "画像の報告",
        "画像の削除を希望する場合は、ページのアドレスと簡単な説明をお送りください。"),
    blog_title="ブログ — 壁紙ガイド",
    blog_intro="壁紙の選び方と使い方の実用ガイド。",
)

# ============================ 한국어 ============================
T["ko"] = dict(
    f_privacy="개인정보처리방침", f_about="소개", f_contact="문의", f_blog="블로그",
    home_h1="무료 HD·4K 배경화면과 아름다운 사진",
    home_lead="휴대폰과 컴퓨터용 이미지 컬렉션을 둘러보고, 저장하고, 다운로드하세요.",
    home_about_h="DexoGallery 소개",
    home_about=P(
        "DexoGallery는 자연과 풍경, 야경, 자동차, 동물, 음식, 꽃, 디지털 아트 등 배경화면과 아름다운 사진을 모은 무료 갤러리입니다. 이미지를 열면 큰 미리보기, 짧은 설명, 관련 이미지를 볼 수 있으며 다운로드하거나 핀에 저장할 수 있습니다.",
        "검색 탭에서 키워드로 이미지를 찾고, 언어 버튼으로 인터페이스 언어를 바꿀 수 있습니다. 배경화면 고르는 팁은 블로그에서 확인하세요."),
    home_all_h="모든 이미지",
    img_back="갤러리로 돌아가기", img_download="이미지 다운로드", img_tags_h="태그", img_related_h="더 많은 이미지",
    img_desc_tpl="“{name}”은(는) DexoGallery 컬렉션의 고화질 이미지입니다. 담긴 내용: {tags}. 휴대폰이나 컴퓨터 배경화면으로 사용하거나, 개인용으로 다운로드하거나, 핀에 저장해 나중에 다시 볼 수 있습니다.",
    privacy_title="개인정보처리방침",
    privacy_html=S(
        "수집하는 정보",
        "DexoGallery는 계정이 필요 없으며 이름, 이메일 주소, 전화번호를 요구하지 않습니다. 저장한 핀과 선택한 언어는 사용자의 브라우저(local storage)에만 저장되며 당사 서버로 전송되지 않습니다. 브라우저 데이터를 지우면 언제든지 삭제할 수 있습니다.",
        "쿠키 및 광고",
        "당사는 Google을 포함한 제3자 공급업체가 제공하는 광고를 표시할 수 있습니다. Google을 포함한 제3자 공급업체는 사용자가 이 웹사이트나 다른 웹사이트를 이전에 방문한 기록을 바탕으로 광고를 게재하기 위해 쿠키를 사용합니다. 광고 쿠키를 사용하면 Google과 파트너가 이 사이트 및/또는 인터넷상의 다른 사이트 방문 기록을 바탕으로 광고를 게재할 수 있습니다. Google 광고 설정(adssettings.google.com) 또는 www.aboutads.info에서 맞춤 광고를 해제할 수 있습니다.",
        "로그 데이터",
        "대부분의 웹사이트와 마찬가지로 호스팅 제공업체는 IP 주소, 브라우저 및 기기 유형, 방문한 페이지, 방문 시간 등의 기술 데이터를 자동으로 기록할 수 있습니다. 이 데이터는 보안, 문제 해결, 익명 통계 목적으로만 사용합니다.",
        "어린이 및 외부 링크",
        "DexoGallery는 13세 미만 어린이를 대상으로 하지 않으며, 어린이의 개인정보를 의도적으로 수집하지 않습니다. 당사 페이지에는 다른 웹사이트로 연결되는 링크가 있을 수 있으며, 해당 사이트의 콘텐츠나 개인정보 처리 방식에 대해 책임지지 않습니다.",
        "변경 및 문의",
        "이 방침은 수시로 업데이트될 수 있으며 최신 버전은 항상 이 페이지에 게시됩니다. 최종 업데이트: 2026년 12월. 궁금한 점은 {E}(으)로 문의해 주세요."),
    about_title="DexoGallery 소개",
    about_html=S(
        "DexoGallery란?",
        "DexoGallery는 풍경, 도시, 자동차, 동물, 음식, 예술 등 고화질 배경화면과 이미지를 모은 무료 컬렉션입니다. 둘러보고, 검색하고, 개인 핀에 저장하고, 휴대폰이나 데스크톱 배경으로 다운로드할 수 있습니다.",
        "이미지는 이렇게 만들어집니다",
        "이미지는 소규모 팀이 선별하고 준비하며, 일부는 AI 이미지 도구의 도움으로 제작됩니다. 모든 이미지에는 쉽게 찾을 수 있도록 짧은 설명과 태그가 붙어 있습니다. 이미지는 개인적인 용도로 제공됩니다. 이 사이트의 이미지가 귀하의 권리를 침해한다고 생각되면 {E}(으)로 연락해 주세요. 신속히 검토하고 삭제하겠습니다."),
    contact_title="문의하기",
    contact_html=S(
        "연락처",
        "질문, 제안, 제휴 요청, 저작권 관련 문의를 기다립니다. 이메일: {E}. 보통 영업일 기준 2~3일 내에 답변드립니다.",
        "이미지 신고",
        "이미지 삭제를 요청하려면 페이지 주소와 간단한 설명을 보내 주세요."),
    blog_title="블로그 — 배경화면 가이드",
    blog_intro="배경화면을 고르고 사용하는 실용 가이드.",
)

# ============================ MAQOLALAR (en, uz, ru) ============================
ARTICLES = ["phone-wallpaper-guide", "hd-vs-4k-wallpapers", "wallpaper-colors-and-mood"]

ART = {
"en": {
 "art1_title": "How to Choose the Perfect Wallpaper for Your Phone",
 "art1_html": A("A wallpaper is the first thing you see every time you pick up your phone, so it is worth choosing one that looks good and works well with your icons. Here are four simple rules that make the choice easier.",
   "Match the picture to your screen",
   "Most modern phones have tall screens with ratios close to 19.5:9 or 20:9. A vertical picture fits best, while a horizontal one is cropped to its centre, so make sure the main subject sits in the middle. For a sharp result, pick an image whose resolution is at least that of your screen, for example 1080×2400 pixels.",
   "Keep your icons readable",
   "Very busy pictures with lots of small details can make app names hard to read. Look for images with calm areas such as sky, water or a soft blurred background where your icons will sit. Darker wallpapers usually keep white icon labels clear, and on OLED screens dark pixels use slightly less power.",
   "Treat the lock screen and home screen differently",
   "The lock screen shows a large clock, so leave some empty space near the top and use your most striking picture there. For the home screen, a calmer image with fewer contrasts is usually more comfortable for everyday use.",
   "Refresh it from time to time",
   "Changing your wallpaper every few weeks keeps your phone feeling new. Save the pictures you like to your pins so you can return to them, and try different themes such as nature, cities or abstract art until you find your style."),
 "art2_title": "HD vs 4K Wallpapers: What Is the Difference?",
 "art2_html": A("You will often see wallpapers labelled HD, Full HD or 4K. These labels describe resolution, which is the number of pixels in the picture. More pixels can mean more detail, but only when your screen can show them.",
   "The numbers",
   "HD is usually 1280×720 pixels, Full HD is 1920×1080 and 4K, also called Ultra HD, is 3840×2160. A 4K picture has about 8.3 million pixels, which is four times as many as Full HD with about 2.1 million.",
   "What matters on a phone",
   "Many phones have screens around 1080×2400 or 1440×3200 pixels. A 4K picture is simply scaled down to fit, so the difference on screen is small. Higher resolution still helps when the wallpaper moves slightly with a parallax effect or when you crop it to a different shape.",
   "What matters on a computer",
   "On a Full HD monitor a 4K wallpaper will look almost the same as a Full HD one. On a 1440p or 4K monitor, or on a large TV, the extra detail is easy to notice. Match the wallpaper to your monitor's native resolution for the best result.",
   "File size",
   "A 4K JPEG picture often weighs several megabytes. If you have limited storage or a slow connection, a Full HD version is a sensible choice. When in doubt, download the highest resolution available and let your device scale it."),
 "art3_title": "Wallpaper Colors and Mood: Does It Really Matter?",
 "art3_html": A("People often say that colors change how we feel, and many choose wallpapers to match their mood. Scientific findings on color and emotion are mixed, and effects are usually small and personal, but a few practical ideas are worth trying.",
   "Cool and warm tones",
   "Blues and greens are commonly described as calm and fresh, which is why many people choose ocean, forest or sky pictures for relaxing. Oranges, reds and golden tones feel warmer and more energetic, which can suit a sunrise or a cozy evening scene.",
   "Simple pictures reduce clutter",
   "A minimal wallpaper with one clear subject gives your eyes a place to rest. If your phone is full of notifications and icons, a simple picture can make the screen feel less crowded than a detailed collage.",
   "Contrast and readability",
   "High-contrast, very bright pictures can make white text hard to read and can feel tiring in a dark room. Many people prefer darker or slightly muted images at night and lighter ones during the day.",
   "Make it personal",
   "There is no single best color. Try a few different styles for a week each and notice which one you enjoy looking at most. The right wallpaper is simply the one that makes you feel good when you pick up your device."),
},
"uz": {
 "art1_title": "Telefoningiz uchun mukammal oboyni qanday tanlash kerak",
 "art1_html": A("Oboy telefonni qo'lingizga olganingizda birinchi ko'radigan narsangiz, shuning uchun chiroyli ko'rinadigan va ikonkalar bilan yaxshi uyg'unlashadigan oboyni tanlash arziydi. Tanlovni osonlashtiradigan to'rtta oddiy qoida.",
   "Rasmni ekraningizga moslang",
   "Zamonaviy telefonlarning ko'pchiligida ekran nisbati 19,5:9 yoki 20:9 atrofida bo'lgan baland ekranlar bor. Vertikal rasm eng yaxshi mos keladi, gorizontal rasm esa o'rtasidan qirqiladi, shuning uchun asosiy obyekt markazda bo'lsin. Aniq ko'rinish uchun ekraningiz o'lchamidan (masalan, 1080×2400 piksel) kam bo'lmagan rasmni tanlang.",
   "Ikonkalar o'qilishi saqlansin",
   "Mayda tafsilotlarga to'la juda gavjum rasmlarda ilova nomlarini o'qish qiyin bo'ladi. Ikonkalaringiz joylashadigan joyda osmon, suv yoki yumshoq xira fon kabi sokin qismlari bor rasmlarni qidiring. To'qroq oboylarda oq yozuvlar odatda aniq ko'rinadi, OLED ekranlarda qora piksellar esa biroz kamroq quvvat sarflaydi.",
   "Qulflangan ekran va asosiy ekranga turlicha yondashing",
   "Qulflangan ekranda katta soat ko'rinadi, shuning uchun yuqori qismida bo'sh joy qoldiring va eng ta'sirli rasmingizni shu yerga qo'ying. Asosiy ekran uchun kontrasti kam, sokinroq rasm kundalik foydalanishda qulayroq.",
   "Vaqti-vaqti bilan yangilab turing",
   "Oboyni har bir necha haftada almashtirish telefoningizni yangidek his qildiradi. Yoqqan rasmlaringizni pinlarga saqlang va o'z uslubingizni topguncha tabiat, shaharlar yoki abstrakt san'at kabi turli mavzularni sinab ko'ring."),
 "art2_title": "HD va 4K oboylar: farqi nimada?",
 "art2_html": A("Oboylarda ko'pincha HD, Full HD yoki 4K yozuvlarini ko'rasiz. Bu yozuvlar rasmdagi piksellar soni bo'lgan o'lchamni bildiradi. Piksellar ko'p bo'lsa, tafsilotlar ham ko'p bo'lishi mumkin, lekin faqat ekraningiz ularni ko'rsata olsagina.",
   "Raqamlar",
   "HD odatda 1280×720 piksel, Full HD — 1920×1080, 4K (Ultra HD) esa 3840×2160. 4K rasmda taxminan 8,3 million piksel bor, bu taxminan 2,1 million pikselli Full HD dan to'rt barobar ko'p.",
   "Telefonda nima muhim",
   "Ko'p telefonlar ekrani 1080×2400 yoki 1440×3200 piksel atrofida. 4K rasm shunchaki ekranga moslab kichraytiriladi, shuning uchun ekrandagi farq kichik bo'ladi. Baribir yuqori o'lcham oboy parallaks effekti bilan biroz siljiganda yoki uni boshqa shaklga qirqganingizda yordam beradi.",
   "Kompyuterda nima muhim",
   "Full HD monitorda 4K oboy deyarli Full HD dagidek ko'rinadi. 1440p yoki 4K monitorda, shuningdek katta televizorda qo'shimcha tafsilotlar yaqqol seziladi. Eng yaxshi natija uchun oboyni monitoringizning asl o'lchamiga moslang.",
   "Fayl hajmi",
   "4K JPEG rasm ko'pincha bir necha megabayt og'irlikda bo'ladi. Xotira yoki internet tezligi cheklangan bo'lsa, Full HD variant maqbul tanlov. Ikkilansangiz, mavjud eng yuqori o'lchamni yuklab oling, qurilmangiz uni o'zi moslashtiradi."),
 "art3_title": "Oboy ranglari va kayfiyat: bu haqiqatan ham muhimmi?",
 "art3_html": A("Odamlar ko'pincha ranglar bizning his-tuyg'ularimizga ta'sir qiladi deyishadi va ko'pchilik oboyni kayfiyatiga qarab tanlaydi. Rang va his-tuyg'u haqidagi ilmiy xulosalar turlicha, ta'sir odatda kichik va shaxsiy, lekin sinab ko'rishga arziydigan bir nechta amaliy g'oyalar bor.",
   "Sovuq va iliq ranglar",
   "Ko'k va yashil ranglar odatda sokin va tetiklantiruvchi deb ta'riflanadi, shuning uchun ko'pchilik dam olish uchun okean, o'rmon yoki osmon rasmlarini tanlaydi. To'q sariq, qizil va oltin ranglar iliqroq va baquvvatroq tuyuladi, bu quyosh chiqishi yoki shinam kechki manzaraga mos kelishi mumkin.",
   "Oddiy rasmlar tartibsizlikni kamaytiradi",
   "Bitta aniq obyektli minimal oboy ko'zingizga dam beradi. Telefoningiz bildirishnomalar va ikonkalarga to'la bo'lsa, oddiy rasm ekranni tafsilotli kollajga qaraganda kamroq gavjum qilib ko'rsatishi mumkin.",
   "Kontrast va o'qilishi",
   "Kontrasti baland, juda yorqin rasmlarda oq matnni o'qish qiyinlashadi va qorong'i xonada ko'zni charchatishi mumkin. Ko'pchilik kechasi to'qroq yoki biroz xira, kunduzi esa yorug'roq rasmlarni afzal ko'radi.",
   "O'zingizga moslang",
   "Yagona eng yaxshi rang yo'q. Bir necha xil uslubni bir haftadan sinab ko'ring va qaysi biriga qarashni ko'proq yoqtirishingizni kuzating. To'g'ri oboy — qurilmangizni qo'lingizga olganingizda o'zingizni yaxshi his qildiradigan oboydir."),
},
"ru": {
 "art1_title": "Как выбрать идеальные обои для телефона",
 "art1_html": A("Обои — первое, что вы видите, каждый раз беря телефон в руки, поэтому стоит выбрать такие, которые хорошо выглядят и сочетаются со значками. Вот четыре простых правила, которые упростят выбор.",
   "Подберите картинку под экран",
   "У большинства современных телефонов высокие экраны с соотношением сторон около 19,5:9 или 20:9. Лучше всего подходит вертикальное изображение, а горизонтальное обрезается по центру, поэтому главный объект должен находиться посередине. Для чёткости выбирайте картинку с разрешением не ниже разрешения экрана, например 1080×2400 пикселей.",
   "Сохраните читаемость значков",
   "Слишком пёстрые картинки с множеством мелких деталей затрудняют чтение названий приложений. Ищите изображения со спокойными областями — небо, вода или мягкий размытый фон — там, где будут стоять значки. На тёмных обоях белые подписи обычно хорошо видны, а на OLED-экранах тёмные пиксели потребляют чуть меньше энергии.",
   "Разные обои для экрана блокировки и главного экрана",
   "На экране блокировки отображаются крупные часы, поэтому оставьте вверху немного свободного места и поставьте туда самую эффектную картинку. Для главного экрана обычно удобнее более спокойное изображение с меньшим контрастом.",
   "Обновляйте время от времени",
   "Смена обоев раз в несколько недель помогает телефону не надоедать. Сохраняйте понравившиеся картинки в пины, чтобы вернуться к ним, и пробуйте разные темы — природу, города, абстракцию, — пока не найдёте свой стиль."),
 "art2_title": "Обои HD и 4K: в чём разница?",
 "art2_html": A("Часто можно встретить обои с пометкой HD, Full HD или 4K. Эти обозначения описывают разрешение — количество пикселей в картинке. Больше пикселей может означать больше деталей, но только если экран способен их показать.",
   "Цифры",
   "HD — это обычно 1280×720 пикселей, Full HD — 1920×1080, а 4K, или Ultra HD, — 3840×2160. В 4K-картинке около 8,3 млн пикселей, то есть вчетверо больше, чем в Full HD (около 2,1 млн).",
   "Что важно на телефоне",
   "У многих телефонов экран около 1080×2400 или 1440×3200 пикселей. 4K-картинка просто уменьшается под экран, поэтому разница на экране невелика. Но высокое разрешение всё равно помогает, если обои слегка смещаются за счёт эффекта параллакса или вы обрезаете их под другую форму.",
   "Что важно на компьютере",
   "На Full HD-мониторе 4K-обои выглядят почти так же, как Full HD. На мониторе 1440p или 4K, а также на большом телевизоре лишние детали хорошо заметны. Для лучшего результата подбирайте обои под родное разрешение монитора.",
   "Размер файла",
   "4K-картинка в формате JPEG часто весит несколько мегабайт. Если память ограничена или интернет медленный, разумным выбором будет версия Full HD. Если сомневаетесь, скачайте максимальное доступное разрешение — устройство само подгонит размер."),
 "art3_title": "Цвет обоев и настроение: действительно ли это важно?",
 "art3_html": A("Люди часто говорят, что цвета влияют на наше самочувствие, и многие выбирают обои под настроение. Научные данные о связи цвета и эмоций неоднозначны, а эффект обычно невелик и индивидуален, но несколько практических идей стоит попробовать.",
   "Холодные и тёплые тона",
   "Синий и зелёный цвета обычно описывают как спокойные и свежие, поэтому многие выбирают картинки с океаном, лесом или небом для расслабления. Оранжевые, красные и золотистые тона кажутся теплее и энергичнее — они подойдут для рассвета или уютного вечернего пейзажа.",
   "Простые картинки уменьшают визуальный шум",
   "Минималистичные обои с одним чётким объектом дают глазам отдых. Если телефон полон уведомлений и значков, простая картинка может сделать экран менее перегруженным, чем детализированный коллаж.",
   "Контраст и читаемость",
   "Очень яркие контрастные картинки затрудняют чтение белого текста и могут утомлять в тёмной комнате. Многие предпочитают более тёмные или слегка приглушённые изображения вечером и более светлые днём.",
   "Сделайте по-своему",
   "Единственного лучшего цвета не существует. Попробуйте по неделе несколько разных стилей и заметьте, на какой вам приятнее всего смотреть. Правильные обои — это те, с которыми вам хорошо, когда вы берёте устройство в руки."),
},
}
