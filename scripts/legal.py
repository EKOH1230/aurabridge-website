# -*- coding: utf-8 -*-
"""Legal notice, privacy policy, cookie policy and terms of use, in five languages.

Facts only the company knows are marked 【待补】 (TODO). Do not fill them from outside sources.
The privacy and cookie wording describes what the site was found to do on 8 December 2026:
no cookies, no sessionStorage, no third-party requests, one localStorage key ("ab-theme"),
and a quote form that only prepares an email in the visitor's own mail application.
"""

TODO = '<mark class="todo-gap">【待补】</mark>'
COMPANY = "Hong Kong Bright Bridge Group Co., Limited"
HOLDING = "FLAT/RM 617A 6/F, GLOBAL PLAZA NO. 1, SHA TSUI ROAD, TSUEN WAN, HONG KONG"
MAIL = "ohashi@brightbridgegroup.com"
PHONE = '<a href="tel:+8676989399795">+86 769 8939 9795</a>'
DOMAIN = "aurabridge.co"
GH_ADDR = "GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, United States"
GH_SUPPORT = "https://support.github.com"
GH_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
GH_PAGES_DOC = "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages"
CNIL = "https://www.cnil.fr"
EDPB = "https://www.edpb.europa.eu/about-edpb/about-edpb/members_en"
ICO = "https://ico.org.uk"

KINDS = ("legal", "privacy", "cookies", "terms")
FILES = {k: f"{k}.html" for k in KINDS}


def a(href: str, text: str | None = None) -> str:
    return f'<a href="{href}">{text or href}</a>'


M = a(f"mailto:{MAIL}", MAIL)

# Footer, breadcrumb and h1 labels.
LABELS = {
    "en": {"legal": "Legal notice", "privacy": "Privacy policy", "cookies": "Cookie policy", "terms": "Terms of use"},
    "fr": {"legal": "Mentions légales", "privacy": "Politique de confidentialité", "cookies": "Politique de cookies", "terms": "Conditions d’utilisation"},
    "de": {"legal": "Impressum", "privacy": "Datenschutzerklärung", "cookies": "Cookie-Richtlinie", "terms": "Nutzungsbedingungen"},
    "es": {"legal": "Aviso legal", "privacy": "Política de privacidad", "cookies": "Política de cookies", "terms": "Condiciones de uso"},
    "zh": {"legal": "法律声明", "privacy": "隐私政策", "cookies": "Cookie 政策", "terms": "使用条款"},
}

UPDATED = {
    "en": "Last updated: 8 December 2026",
    "fr": "Dernière mise à jour : 8 décembre 2026",
    "de": "Zuletzt aktualisiert: 8. Dezember 2026",
    "es": "Última actualización: 8 de diciembre de 2026",
    "zh": "最后更新：2026 年 12 月 8 日",
}

DESC = {
    "en": {
        "legal": "Legal notice for aurabridge.co: publisher, host, intellectual property and image credits.",
        "privacy": "How Hong Kong Bright Bridge Group Co., Limited processes personal data received through aurabridge.co, under the GDPR.",
        "cookies": "Cookies and browser storage on aurabridge.co: no cookies, no trackers, one display preference.",
        "terms": "Terms of use of aurabridge.co, a B2B product information website.",
    },
    "fr": {
        "legal": "Mentions légales du site aurabridge.co : éditeur, hébergeur, propriété intellectuelle et crédits.",
        "privacy": "Comment Hong Kong Bright Bridge Group Co., Limited traite les données personnelles reçues via aurabridge.co, conformément au RGPD.",
        "cookies": "Cookies et stockage dans le navigateur sur aurabridge.co : aucun cookie, aucun traceur, une seule préférence d’affichage.",
        "terms": "Conditions d’utilisation du site aurabridge.co, site d’information produits destiné aux professionnels.",
    },
    "de": {
        "legal": "Impressum von aurabridge.co: Anbieter, Hosting, geistiges Eigentum und Bildnachweise.",
        "privacy": "Wie Hong Kong Bright Bridge Group Co., Limited personenbezogene Daten aus aurabridge.co nach der DSGVO verarbeitet.",
        "cookies": "Cookies und Browserspeicher auf aurabridge.co: keine Cookies, keine Tracker, eine Anzeigeeinstellung.",
        "terms": "Nutzungsbedingungen von aurabridge.co, einer B2B-Website mit Produktinformationen.",
    },
    "es": {
        "legal": "Aviso legal de aurabridge.co: titular, alojamiento, propiedad intelectual y créditos de imágenes.",
        "privacy": "Cómo Hong Kong Bright Bridge Group Co., Limited trata los datos personales recibidos a través de aurabridge.co, conforme al RGPD.",
        "cookies": "Cookies y almacenamiento del navegador en aurabridge.co: sin cookies, sin rastreadores, una preferencia de visualización.",
        "terms": "Condiciones de uso de aurabridge.co, sitio de información de productos para profesionales.",
    },
    "zh": {
        "legal": "aurabridge.co 法律声明：发布者、托管方、知识产权和图片来源。",
        "privacy": "Hong Kong Bright Bridge Group Co., Limited 如何依照 GDPR 处理通过 aurabridge.co 收到的个人数据。",
        "cookies": "aurabridge.co 的 Cookie 与浏览器存储：不使用 cookie，不使用追踪工具，只保存一项显示偏好。",
        "terms": "aurabridge.co 使用条款。本站是面向企业客户的产品信息网站。",
    },
}

# Short notice shown next to the quote form; {link} becomes a link to the privacy policy.
FORM_NOTICE = {
    "en": f"Controller: {COMPANY}. Your name, email, optional company name, chosen model and message are used only to answer your quote or sample request and to follow it up. How long we keep them and your rights (access, rectification, erasure, objection and more) are set out in our {{link}}. No consent box is needed.",
    "fr": f"Responsable du traitement : {COMPANY}. Vos nom, e-mail, société (facultatif), modèle choisi et message servent uniquement à répondre à votre demande de devis ou d’échantillon et à en assurer le suivi. Les durées de conservation et vos droits (accès, rectification, effacement, opposition, etc.) sont précisés dans notre {{link}}. Aucune case de consentement n’est requise.",
    "de": f"Verantwortlicher: {COMPANY}. Name, E-Mail, optional der Firmenname, das gewählte Modell und Ihre Nachricht werden nur verwendet, um Ihre Angebots- oder Musteranfrage zu beantworten und nachzuverfolgen. Speicherdauer und Ihre Rechte (Auskunft, Berichtigung, Löschung, Widerspruch u. a.) finden Sie in unserer {{link}}. Eine Einwilligung per Häkchen ist nicht erforderlich.",
    "es": f"Responsable del tratamiento: {COMPANY}. Su nombre, correo, empresa (opcional), modelo elegido y mensaje se utilizan solo para responder a su solicitud de presupuesto o de muestra y hacer su seguimiento. Los plazos de conservación y sus derechos (acceso, rectificación, supresión, oposición, etc.) figuran en nuestra {{link}}. No se requiere marcar ninguna casilla de consentimiento.",
    "zh": f"数据控制者：{COMPANY}。您的姓名、邮箱、公司名称（选填）、所选型号和留言，只用于回复您的报价或样品请求并进行后续跟进。保存期限及您的权利（查阅、更正、删除、反对等）见{{link}}。无需勾选任何同意框。",
}

# ---------------------------------------------------------------------------
# Legal notice (LCEN art. 6 III; also covers DDG § 5, LSSI art. 10, UK e-commerce rules)
# ---------------------------------------------------------------------------


def legal_body(lang: str) -> str:
    t = TODO
    L = LABELS[lang]
    if lang == "fr":
        return f"""
<p>Conformément à l’article 6, III, de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l’économie numérique (LCEN), les informations suivantes sont portées à la connaissance des utilisateurs du site {DOMAIN} (le « Site »).</p>
<h2>1. Éditeur du Site</h2>
<p>Le Site est édité par {COMPANY}, qui exploite la marque AuraBridge.</p>
<ul>
<li>Forme juridique : société à responsabilité limitée par actions (<span lang="en">company limited by shares</span>) de droit de Hong Kong</li>
<li>Siège social : {HOLDING}</li>
<li>Numéro d’immatriculation au registre des sociétés de Hong Kong (<span lang="en">Companies Registry</span>) : {t}</li>
<li>Capital social : {t}</li>
<li>Numéro de TVA intracommunautaire, le cas échéant : {t}</li>
<li>Courriel : {M}</li>
<li>Téléphone : {PHONE}</li>
</ul>
<h2>2. Directeur de la publication</h2>
<p>Directeur de la publication : {t}</p>
<h2>3. Hébergeur</h2>
<p>Le Site est hébergé par le service GitHub Pages de {GH_ADDR.replace("United States", "États-Unis")}.</p>
<p>Contact : formulaire d’assistance {a(GH_SUPPORT)}. GitHub indique ne pas proposer d’assistance téléphonique. Site : {a("https://pages.github.com")}.</p>
<h2>4. Propriété intellectuelle</h2>
<p>La structure du Site, ses textes, le nom et le logo AuraBridge, ainsi que les photographies et autres éléments qui y figurent sont protégés par le droit de la propriété intellectuelle. Toute reproduction, représentation, adaptation ou diffusion, totale ou partielle, sans l’autorisation écrite préalable de {COMPANY} est interdite, sous réserve des exceptions prévues par la loi, notamment à l’article L. 122-5 du Code de la propriété intellectuelle.</p>
<h2>5. Crédits : images et polices</h2>
<ul>
<li>Photographies des produits : elles représentent les modèles de la gamme et proviennent de {COMPANY} et de ses fournisseurs. Droits d’utilisation : {t}</li>
<li>Le Site n’utilise pas de banque d’images tierce.</li>
<li>Polices : Source Serif 4 et Source Sans 3, conçues par Adobe et diffusées sous licence SIL Open Font License, version 1.1, hébergées sur le Site.</li>
</ul>
<h2>6. Signalement d’un contenu</h2>
<p>Pour signaler un contenu que vous estimez illicite, écrivez à {M} en précisant la page concernée et le motif du signalement.</p>
<h2>7. Données personnelles et cookies</h2>
<p>Le traitement des données personnelles est décrit dans la {a(FILES["privacy"], L["privacy"].lower())} et l’usage du stockage dans le navigateur dans la {a(FILES["cookies"], L["cookies"].lower())}. L’utilisation du Site est régie par les {a(FILES["terms"], L["terms"].lower())}.</p>
"""
    if lang == "en":
        return f"""
<p>This page gives the information required by Article 6(III) of the French law of 21 June 2004 on confidence in the digital economy (LCEN) and by equivalent rules in other countries, for the website {DOMAIN} (the “Site”).</p>
<h2>1. Publisher</h2>
<p>The Site is published by {COMPANY}, which operates the AuraBridge brand.</p>
<ul>
<li>Legal form: company limited by shares under the laws of Hong Kong</li>
<li>Registered office: {HOLDING}</li>
<li>Hong Kong Companies Registry number: {t}</li>
<li>Share capital: {t}</li>
<li>EU VAT number, if any: {t}</li>
<li>Email: {M}</li>
<li>Telephone: {PHONE}</li>
</ul>
<h2>2. Director of publication</h2>
<p>Director of publication (<span lang="fr">directeur de la publication</span>): {t}</p>
<h2>3. Host</h2>
<p>The Site is hosted on the GitHub Pages service of {GH_ADDR}.</p>
<p>Contact: support form at {a(GH_SUPPORT)}. GitHub states that it does not offer telephone support. Website: {a("https://pages.github.com")}.</p>
<h2>4. Intellectual property</h2>
<p>The structure of the Site, its texts, the AuraBridge name and logo, and the photographs and other material on it are protected by intellectual property law. Any reproduction, display, adaptation or distribution, in whole or in part, without the prior written permission of {COMPANY} is prohibited, except where the law allows it.</p>
<h2>5. Credits: images and fonts</h2>
<ul>
<li>Product photographs: they show the models in the range and come from {COMPANY} and its suppliers. Rights of use: {t}</li>
<li>The Site does not use third-party stock images.</li>
<li>Fonts: Source Serif 4 and Source Sans 3, designed by Adobe and licensed under the SIL Open Font License, Version 1.1, hosted on the Site.</li>
</ul>
<h2>6. Reporting content</h2>
<p>To report content you consider unlawful, write to {M}, stating the page concerned and the reason.</p>
<h2>7. Personal data and cookies</h2>
<p>How we handle personal data is described in the {a(FILES["privacy"], L["privacy"].lower())}, and browser storage in the {a(FILES["cookies"], L["cookies"].lower())}. Use of the Site is governed by the {a(FILES["terms"], L["terms"].lower())}.</p>
"""
    if lang == "de":
        return f"""
<p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG) und Art. 6 III des französischen Gesetzes Nr. 2004-575 (LCEN) für die Website {DOMAIN} (die „Website“).</p>
<h2>1. Anbieter</h2>
<p>Die Website wird von {COMPANY} betrieben, die die Marke AuraBridge führt.</p>
<ul>
<li>Rechtsform: Kapitalgesellschaft mit beschränkter Haftung (<span lang="en">company limited by shares</span>) nach dem Recht von Hongkong</li>
<li>Sitz: {HOLDING}</li>
<li>Registernummer beim Companies Registry Hongkong: {t}</li>
<li>Gesellschaftskapital: {t}</li>
<li>Umsatzsteuer-Identifikationsnummer, sofern vorhanden: {t}</li>
<li>E-Mail: {M}</li>
<li>Telefon: {PHONE}</li>
</ul>
<h2>2. Vertretungsberechtigt und inhaltlich verantwortlich</h2>
<p>Vertretungsberechtigte Person und Verantwortlicher für den Inhalt nach § 18 Abs. 2 MStV (<span lang="fr">directeur de la publication</span>): {t}</p>
<h2>3. Hosting</h2>
<p>Die Website wird über den Dienst GitHub Pages von {GH_ADDR.replace("United States", "USA")} bereitgestellt.</p>
<p>Kontakt: Supportformular unter {a(GH_SUPPORT)}. Nach eigenen Angaben bietet GitHub keinen telefonischen Support an. Website: {a("https://pages.github.com")}.</p>
<h2>4. Geistiges Eigentum</h2>
<p>Aufbau, Texte, Name und Logo AuraBridge sowie Fotos und sonstige Inhalte der Website sind urheber- bzw. kennzeichenrechtlich geschützt. Jede vollständige oder teilweise Vervielfältigung, Bearbeitung, Verbreitung oder öffentliche Wiedergabe ohne vorherige schriftliche Zustimmung von {COMPANY} ist untersagt, soweit das Gesetz sie nicht ausdrücklich erlaubt.</p>
<h2>5. Bild- und Schriftnachweise</h2>
<ul>
<li>Produktfotos: Sie zeigen die Modelle des Sortiments und stammen von {COMPANY} und ihren Lieferanten. Nutzungsrechte: {t}</li>
<li>Die Website verwendet keine Bilder aus Stock-Datenbanken Dritter.</li>
<li>Schriften: Source Serif 4 und Source Sans 3, entworfen von Adobe, lizenziert unter der SIL Open Font License, Version 1.1, auf der Website selbst gehostet.</li>
</ul>
<h2>6. Meldung von Inhalten</h2>
<p>Wenn Sie einen Inhalt für rechtswidrig halten, schreiben Sie bitte an {M} und nennen Sie die betroffene Seite und den Grund.</p>
<h2>7. Datenschutz und Cookies</h2>
<p>Die Verarbeitung personenbezogener Daten ist in der {a(FILES["privacy"], L["privacy"])} beschrieben, die Nutzung des Browserspeichers in der {a(FILES["cookies"], L["cookies"])}. Für die Nutzung der Website gelten die {a(FILES["terms"], L["terms"])}.</p>
"""
    if lang == "es":
        return f"""
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI), y del artículo 6, III, de la ley francesa n.º 2004-575 (LCEN), se facilitan los siguientes datos sobre el sitio {DOMAIN} (el «Sitio»).</p>
<h2>1. Titular del Sitio</h2>
<p>El Sitio es publicado por {COMPANY}, que explota la marca AuraBridge.</p>
<ul>
<li>Forma jurídica: sociedad de responsabilidad limitada por acciones (<span lang="en">company limited by shares</span>) conforme al Derecho de Hong Kong</li>
<li>Domicilio social: {HOLDING}</li>
<li>Número de inscripción en el registro mercantil de Hong Kong (<span lang="en">Companies Registry</span>): {t}</li>
<li>Capital social: {t}</li>
<li>Número de IVA intracomunitario, en su caso: {t}</li>
<li>Correo electrónico: {M}</li>
<li>Teléfono: {PHONE}</li>
</ul>
<h2>2. Director de la publicación</h2>
<p>Director de la publicación (<span lang="fr">directeur de la publication</span>): {t}</p>
<h2>3. Alojamiento</h2>
<p>El Sitio está alojado en el servicio GitHub Pages de {GH_ADDR.replace("United States", "Estados Unidos")}.</p>
<p>Contacto: formulario de soporte en {a(GH_SUPPORT)}. GitHub indica que no ofrece asistencia telefónica. Sitio web: {a("https://pages.github.com")}.</p>
<h2>4. Propiedad intelectual</h2>
<p>La estructura del Sitio, sus textos, el nombre y el logotipo AuraBridge, así como las fotografías y demás elementos que contiene, están protegidos por la normativa de propiedad intelectual e industrial. Queda prohibida su reproducción, distribución, comunicación pública o transformación, total o parcial, sin la autorización previa y por escrito de {COMPANY}, salvo en los casos permitidos por la ley.</p>
<h2>5. Créditos: imágenes y tipografías</h2>
<ul>
<li>Fotografías de productos: muestran los modelos de la gama y proceden de {COMPANY} y de sus proveedores. Derechos de uso: {t}</li>
<li>El Sitio no utiliza bancos de imágenes de terceros.</li>
<li>Tipografías: Source Serif 4 y Source Sans 3, diseñadas por Adobe y distribuidas bajo la SIL Open Font License, versión 1.1, alojadas en el propio Sitio.</li>
</ul>
<h2>6. Comunicación de contenidos</h2>
<p>Para comunicar un contenido que considere ilícito, escriba a {M} indicando la página afectada y el motivo.</p>
<h2>7. Datos personales y cookies</h2>
<p>El tratamiento de datos personales se describe en la {a(FILES["privacy"], L["privacy"].lower())} y el uso del almacenamiento del navegador en la {a(FILES["cookies"], L["cookies"].lower())}. El uso del Sitio se rige por las {a(FILES["terms"], L["terms"].lower())}.</p>
"""
    # zh
    return f"""
<p>根据法国 2004 年 6 月 21 日《数字经济信任法》（LCEN）第 6 条第 III 款及其他国家的同类规定，现就网站 {DOMAIN}（“本站”）公布以下信息。</p>
<h2>1. 网站发布者</h2>
<p>本站由 {COMPANY} 发布，该公司经营 AuraBridge 品牌。</p>
<ul>
<li>法律形式：依香港法律设立的股份有限公司（company limited by shares）</li>
<li>注册地址：{HOLDING}</li>
<li>香港公司注册处注册编号：{t}</li>
<li>股本：{t}</li>
<li>欧盟增值税号（如有）：{t}</li>
<li>邮箱：{M}</li>
<li>电话：{PHONE}</li>
</ul>
<h2>2. 出版负责人</h2>
<p>出版负责人（directeur de la publication）：{t}</p>
<h2>3. 托管方</h2>
<p>本站托管于 GitHub Pages 服务，运营方为 {GH_ADDR}。</p>
<p>联系方式：支持表单 {a(GH_SUPPORT)}。GitHub 表示不提供电话支持。网站：{a("https://pages.github.com")}。</p>
<h2>4. 知识产权</h2>
<p>本站的结构、文字、AuraBridge 名称和标识，以及站内照片和其他内容均受知识产权法保护。除法律允许的情形外，未经 {COMPANY} 事先书面许可，不得全部或部分复制、展示、改编或传播。</p>
<h2>5. 图片和字体来源</h2>
<ul>
<li>产品照片：展示本系列各型号，来自 {COMPANY} 及其供应商。使用授权：{t}</li>
<li>本站不使用第三方图库图片。</li>
<li>字体：Source Serif 4 与 Source Sans 3，由 Adobe 设计，依据 SIL Open Font License 1.1 授权，由本站自行托管。</li>
</ul>
<h2>6. 内容举报</h2>
<p>如您认为本站某项内容违法，请写信至 {M}，并说明所涉页面和理由。</p>
<h2>7. 个人数据与 Cookie</h2>
<p>个人数据的处理方式见{a(FILES["privacy"], L["privacy"])}，浏览器存储的使用见{a(FILES["cookies"], L["cookies"])}。本站的使用受{a(FILES["terms"], L["terms"])}约束。</p>
"""


# ---------------------------------------------------------------------------
# Privacy policy (GDPR art. 13)
# ---------------------------------------------------------------------------


def privacy_body(lang: str) -> str:
    t = TODO
    L = LABELS[lang]
    ck = FILES["cookies"]
    if lang == "fr":
        return f"""
<p>La présente politique explique comment {COMPANY} traite les données personnelles reçues par l’intermédiaire du site {DOMAIN}, conformément au règlement (UE) 2016/679 (RGPD), à la loi n° 78-17 du 6 janvier 1978 « Informatique et Libertés » et, pour les personnes situées au Royaume-Uni, au UK GDPR.</p>
<h2>1. Responsable du traitement</h2>
<ul>
<li>Responsable du traitement : {COMPANY}, {HOLDING}</li>
<li>Contact pour toute question relative à vos données : {M}</li>
<li>Délégué à la protection des données (DPO), si la société en a désigné un : {t}</li>
<li>Représentant dans l’Union européenne (article 27 du RGPD) et, le cas échéant, au Royaume-Uni (article 27 du UK GDPR) : {t}</li>
</ul>
<h2>2. Données traitées, finalités et bases légales</h2>
<h3>2.1 Consultation du Site</h3>
<p>Lorsque vous consultez le Site, votre navigateur transmet à l’hébergeur GitHub des données techniques de connexion : adresse IP, date et heure, page demandée, page de provenance, type de navigateur et de système. Selon la documentation de GitHub Pages ({a(GH_PAGES_DOC, "docs.github.com")}), l’adresse IP des visiteurs est enregistrée et conservée à des fins de sécurité, que le visiteur soit connecté à GitHub ou non. Nous n’avons pas accès à ces journaux et ne recevons aucune statistique de visite.</p>
<ul>
<li>Finalité : mettre le Site à disposition et en assurer la sécurité.</li>
<li>Base légale : intérêt légitime (article 6, paragraphe 1, point f, du RGPD) à diffuser un site fiable et sécurisé.</li>
<li>Durée de conservation : fixée par GitHub dans sa {a(GH_PRIVACY, "déclaration de confidentialité")}.</li>
</ul>
<h3>2.2 Demandes de devis et prises de contact</h3>
<p>Le formulaire « Demander un devis » n’envoie rien à un serveur et n’enregistre rien sur le Site. Une fois les champs obligatoires remplis, il ouvre votre logiciel de messagerie avec un e-mail prérempli adressé à {M}. L’e-mail n’est envoyé que si vous l’envoyez vous-même. Il en va de même si vous nous écrivez directement.</p>
<p>Données reçues : votre nom, votre adresse e-mail, le nom de votre société (facultatif), le modèle choisi, votre message, ainsi que les informations que vous ajoutez vous-même (signature, numéro de téléphone, etc.) et les métadonnées de l’e-mail (date, adresse d’envoi). Le nom, l’adresse e-mail, le modèle et le message sont nécessaires pour vous répondre ; sans eux, nous ne pouvons pas traiter votre demande.</p>
<ul>
<li>Finalités : répondre à votre demande de devis, d’échantillon ou d’information, vous adresser une proposition et, le cas échéant, préparer un contrat. Base légale : mesures précontractuelles prises à votre demande (article 6, paragraphe 1, point b, du RGPD).</li>
<li>Finalité : assurer le suivi commercial de votre demande et, à l’adresse professionnelle que vous avez utilisée, vous informer de produits de la gamme en rapport avec votre activité. Base légale : intérêt légitime (article 6, paragraphe 1, point f, du RGPD) à développer des relations commerciales entre professionnels. Vous pouvez vous y opposer à tout moment, sans justification, en écrivant à {M}.</li>
</ul>
<h3>2.3 Préférence d’affichage</h3>
<p>Si vous utilisez le bouton clair/sombre de l’en-tête, votre choix est enregistré dans votre navigateur sous le nom « ab-theme ». Cette information ne contient aucune donnée personnelle, reste sur votre appareil et ne nous est jamais transmise. Voir la {a(ck, L["cookies"].lower())}.</p>
<h3>2.4 Ce que nous ne faisons pas</h3>
<p>Le Site ne dépose aucun cookie et n’utilise ni outil de mesure d’audience, ni publicité, ni module de réseau social, ni police, script ou contenu chargé depuis un service tiers. Il ne propose pas de compte utilisateur. Nous ne vendons pas vos données. Aucune décision fondée exclusivement sur un traitement automatisé, y compris le profilage, au sens de l’article 22 du RGPD, n’est prise à votre égard.</p>
<h2>3. Durées de conservation</h2>
<ul>
<li>Demande restée sans suite : 3 ans à compter de notre dernier contact émanant de vous, puis suppression.</li>
<li>Demande ayant abouti à une relation commerciale : pendant la durée de la relation, puis archivage pendant les durées imposées par la loi (obligations comptables, fiscales et de preuve), puis suppression.</li>
<li>Journaux de l’hébergeur : selon la politique de GitHub (voir point 2.1).</li>
</ul>
<h2>4. Destinataires</h2>
<ul>
<li>Les personnes habilitées de {COMPANY} chargées de traiter votre demande et de la relation commerciale.</li>
<li>Le prestataire de messagerie professionnelle de la société, le service de messagerie d’entreprise de NetEase, en République populaire de Chine, qui héberge la boîte de réception.</li>
<li>GitHub, Inc., hébergeur du Site, pour les données de connexion décrites au point 2.1.</li>
<li>Les autorités administratives ou judiciaires, lorsque la loi l’exige.</li>
</ul>
<h2>5. Transferts hors de l’Espace économique européen</h2>
<ul>
<li>Hong Kong : la société étant établie à Hong Kong, votre e-mail est reçu et traité hors de l’EEE. Hong Kong ne fait pas l’objet d’une décision d’adéquation de la Commission européenne.</li>
<li>République populaire de Chine : la messagerie de la société y est hébergée. La Chine ne fait pas l’objet d’une décision d’adéquation.</li>
<li>Garanties appliquées à ces transferts (article 46 du RGPD) : {t}</li>
<li>États-Unis : GitHub indique adhérer au cadre de protection des données UE–États-Unis (Data Privacy Framework), qui fait l’objet d’une décision d’adéquation de la Commission européenne du 10 juillet 2023, et recourir aux clauses contractuelles types adoptées par la décision d’exécution (UE) 2021/914.</li>
</ul>
<p>Vous pouvez obtenir des informations sur ces garanties en écrivant à {M}.</p>
<h2>6. Vos droits</h2>
<p>Dans les conditions prévues par le RGPD, vous disposez des droits suivants :</p>
<ul>
<li>droit d’accès à vos données (article 15) ;</li>
<li>droit de rectification (article 16) ;</li>
<li>droit à l’effacement (article 17) ;</li>
<li>droit à la limitation du traitement (article 18) ;</li>
<li>droit à la portabilité de vos données, lorsque le traitement repose sur un contrat ou sur votre consentement et est automatisé (article 20) ;</li>
<li>droit d’opposition au traitement fondé sur notre intérêt légitime, et droit de vous opposer à tout moment, sans justification, à la prospection commerciale (article 21) ;</li>
<li>droit de retirer à tout moment votre consentement lorsqu’un traitement repose sur celui-ci, sans que cela remette en cause la licéité du traitement effectué avant le retrait (article 7, paragraphe 3). Le Site ne recueille actuellement aucun consentement ;</li>
<li>en France, droit de définir des directives relatives au sort de vos données après votre décès (article 85 de la loi « Informatique et Libertés »).</li>
</ul>
<p>Pour exercer vos droits, écrivez à {M} en indiquant « Données personnelles » dans l’objet. En cas de doute raisonnable sur votre identité, nous pouvons vous demander une information complémentaire. Nous répondons dans un délai d’un mois à compter de la réception de la demande. Ce délai peut être prolongé de deux mois compte tenu de la complexité ou du nombre de demandes ; vous en serez alors informé dans le premier mois (article 12, paragraphe 3). L’exercice de vos droits est gratuit, sauf demande manifestement infondée ou excessive.</p>
<h2>7. Réclamation auprès d’une autorité de contrôle</h2>
<p>Vous pouvez introduire une réclamation auprès d’une autorité de contrôle, notamment dans l’État membre de votre résidence habituelle, de votre lieu de travail ou du lieu où la violation aurait été commise (article 77 du RGPD) :</p>
<ul>
<li>France : Commission nationale de l’informatique et des libertés (CNIL), 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, {a(CNIL)} ;</li>
<li>autres pays de l’UE et de l’EEE : liste des autorités sur le site du Comité européen de la protection des données, {a(EDPB, "edpb.europa.eu")} ;</li>
<li>Royaume-Uni : Information Commissioner’s Office (ICO), {a(ICO)}.</li>
</ul>
<h2>8. Modification de la présente politique</h2>
<p>Nous pouvons modifier la présente politique, notamment si le fonctionnement du Site change. La date de dernière mise à jour figure en haut de la page.</p>
"""
    if lang == "en":
        return f"""
<p>This policy explains how {COMPANY} processes personal data received through the website {DOMAIN}, in accordance with Regulation (EU) 2016/679 (GDPR), the French Data Protection Act of 6 January 1978 and, for people in the United Kingdom, the UK GDPR.</p>
<h2>1. Controller</h2>
<ul>
<li>Controller: {COMPANY}, {HOLDING}</li>
<li>Contact for any question about your data: {M}</li>
<li>Data protection officer (DPO), if the company has appointed one: {t}</li>
<li>Representative in the European Union (Article 27 GDPR) and, where applicable, in the United Kingdom (Article 27 UK GDPR): {t}</li>
</ul>
<h2>2. Data we process, purposes and legal bases</h2>
<h3>2.1 Visiting the Site</h3>
<p>When you visit the Site, your browser sends technical connection data to the host, GitHub: IP address, date and time, the page requested, the referring page, and browser and system type. According to the GitHub Pages documentation ({a(GH_PAGES_DOC, "docs.github.com")}), visitors’ IP addresses are logged and stored for security purposes, whether or not the visitor is signed in to GitHub. We have no access to these logs and receive no visitor statistics.</p>
<ul>
<li>Purpose: to make the Site available and keep it secure.</li>
<li>Legal basis: legitimate interest (Article 6(1)(f) GDPR) in running a reliable and secure website.</li>
<li>Retention: set by GitHub in its {a(GH_PRIVACY, "privacy statement")}.</li>
</ul>
<h3>2.2 Quote requests and enquiries</h3>
<p>The “Request a quote” form sends nothing to a server and stores nothing on the Site. Once the required fields are complete, it opens your email application with a pre-filled message to {M}. The email is sent only if you send it yourself. The same applies if you write to us directly.</p>
<p>Data we receive: your name, email address, company name (optional), the model you chose, your message, any information you add yourself (signature, phone number and so on) and the email metadata (date, sending address). Name, email address, model and message are needed to reply; without them we cannot handle your request.</p>
<ul>
<li>Purpose: to answer your request for a quote, sample or information, send you a proposal and, where relevant, prepare a contract. Legal basis: steps taken at your request before entering into a contract (Article 6(1)(b) GDPR).</li>
<li>Purpose: to follow up your request commercially and, at the business address you used, tell you about products in the range related to your business. Legal basis: legitimate interest (Article 6(1)(f) GDPR) in developing business-to-business relationships. You may object at any time, without giving a reason, by writing to {M}.</li>
</ul>
<h3>2.3 Display preference</h3>
<p>If you use the light/dark button in the header, your choice is saved in your browser under the name “ab-theme”. It contains no personal data, stays on your device and is never sent to us. See the {a(ck, L["cookies"].lower())}.</p>
<h3>2.4 What we do not do</h3>
<p>The Site sets no cookies and uses no audience measurement, advertising, social media plugins, or fonts, scripts or content loaded from a third-party service. It has no user accounts. We do not sell your data. No decision based solely on automated processing, including profiling, within the meaning of Article 22 GDPR is taken about you.</p>
<h2>3. Retention periods</h2>
<ul>
<li>Requests that do not lead further: 3 years from our last contact initiated by you, then deleted.</li>
<li>Requests that lead to a business relationship: for the duration of the relationship, then archived for the periods required by law (accounting, tax and evidence obligations), then deleted.</li>
<li>Host logs: under GitHub’s policy (see section 2.1).</li>
</ul>
<h2>4. Recipients</h2>
<ul>
<li>Authorised staff of {COMPANY} who handle your request and the business relationship.</li>
<li>The company’s business email provider, NetEase’s enterprise email service in the People’s Republic of China, which hosts the mailbox.</li>
<li>GitHub, Inc., the Site’s host, for the connection data described in section 2.1.</li>
<li>Public or judicial authorities, where the law requires it.</li>
</ul>
<h2>5. Transfers outside the European Economic Area</h2>
<ul>
<li>Hong Kong: the company is established in Hong Kong, so your email is received and handled outside the EEA. Hong Kong is not covered by a European Commission adequacy decision.</li>
<li>People’s Republic of China: the company’s mailbox is hosted there. China is not covered by an adequacy decision.</li>
<li>Safeguards applied to these transfers (Article 46 GDPR): {t}</li>
<li>United States: GitHub states that it adheres to the EU-U.S. Data Privacy Framework, covered by a European Commission adequacy decision of 10 July 2023, and uses the standard contractual clauses adopted by Commission Implementing Decision (EU) 2021/914.</li>
</ul>
<p>You can obtain information about these safeguards by writing to {M}.</p>
<h2>6. Your rights</h2>
<p>Under the conditions set by the GDPR, you have the following rights:</p>
<ul>
<li>right of access to your data (Article 15);</li>
<li>right to rectification (Article 16);</li>
<li>right to erasure (Article 17);</li>
<li>right to restriction of processing (Article 18);</li>
<li>right to data portability, where processing is based on a contract or on your consent and is carried out by automated means (Article 20);</li>
<li>right to object to processing based on our legitimate interest, and to object at any time, without giving a reason, to direct marketing (Article 21);</li>
<li>right to withdraw your consent at any time where processing is based on it, without affecting the lawfulness of processing before withdrawal (Article 7(3)). The Site does not currently collect any consent;</li>
<li>in France, the right to give instructions on what happens to your data after your death (Article 85 of the French Data Protection Act).</li>
</ul>
<p>To exercise your rights, write to {M} with “Personal data” in the subject line. If we have reasonable doubts about your identity, we may ask for additional information. We reply within one month of receiving your request. This period may be extended by two further months, given the complexity or number of requests; if so, we will tell you within the first month (Article 12(3)). Exercising your rights is free of charge, unless a request is manifestly unfounded or excessive.</p>
<h2>7. Complaints to a supervisory authority</h2>
<p>You may lodge a complaint with a supervisory authority, in particular in the Member State of your habitual residence, place of work or place of the alleged infringement (Article 77 GDPR):</p>
<ul>
<li>France: Commission nationale de l’informatique et des libertés (CNIL), 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, {a(CNIL)};</li>
<li>other EU and EEA countries: list of authorities on the European Data Protection Board website, {a(EDPB, "edpb.europa.eu")};</li>
<li>United Kingdom: Information Commissioner’s Office (ICO), {a(ICO)}.</li>
</ul>
<h2>8. Changes to this policy</h2>
<p>We may change this policy, in particular if the way the Site works changes. The date of the last update is shown at the top of the page.</p>
"""
    if lang == "de":
        return f"""
<p>Diese Datenschutzerklärung beschreibt, wie {COMPANY} personenbezogene Daten verarbeitet, die über die Website {DOMAIN} eingehen, nach der Verordnung (EU) 2016/679 (DSGVO), dem französischen Datenschutzgesetz vom 6. Januar 1978 und, für Personen im Vereinigten Königreich, der UK GDPR.</p>
<h2>1. Verantwortlicher</h2>
<ul>
<li>Verantwortlicher: {COMPANY}, {HOLDING}</li>
<li>Kontakt für alle Fragen zu Ihren Daten: {M}</li>
<li>Datenschutzbeauftragter, sofern die Gesellschaft einen benannt hat: {t}</li>
<li>Vertreter in der Europäischen Union (Art. 27 DSGVO) und gegebenenfalls im Vereinigten Königreich (Art. 27 UK GDPR): {t}</li>
</ul>
<h2>2. Verarbeitete Daten, Zwecke und Rechtsgrundlagen</h2>
<h3>2.1 Besuch der Website</h3>
<p>Beim Aufruf der Website übermittelt Ihr Browser technische Verbindungsdaten an den Hoster GitHub: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, verweisende Seite sowie Browser- und Systemtyp. Laut der Dokumentation von GitHub Pages ({a(GH_PAGES_DOC, "docs.github.com")}) wird die IP-Adresse der Besucher aus Sicherheitsgründen protokolliert und gespeichert, unabhängig davon, ob der Besucher bei GitHub angemeldet ist. Wir haben keinen Zugriff auf diese Protokolle und erhalten keine Besuchsstatistiken.</p>
<ul>
<li>Zweck: Bereitstellung und Sicherheit der Website.</li>
<li>Rechtsgrundlage: berechtigtes Interesse (Art. 6 Abs. 1 lit. f DSGVO) an einer zuverlässigen und sicheren Website.</li>
<li>Speicherdauer: von GitHub in seiner {a(GH_PRIVACY, "Datenschutzerklärung")} festgelegt.</li>
</ul>
<h3>2.2 Angebotsanfragen und Kontaktaufnahme</h3>
<p>Das Formular „Angebot anfordern“ sendet nichts an einen Server und speichert nichts auf der Website. Sind die Pflichtfelder ausgefüllt, öffnet es Ihr E-Mail-Programm mit einer vorbereiteten Nachricht an {M}. Die E-Mail wird nur versendet, wenn Sie sie selbst absenden. Dasselbe gilt, wenn Sie uns direkt schreiben.</p>
<p>Empfangene Daten: Name, E-Mail-Adresse, Firmenname (optional), gewähltes Modell, Ihre Nachricht, von Ihnen selbst ergänzte Angaben (Signatur, Telefonnummer usw.) sowie die Metadaten der E-Mail (Datum, Absenderadresse). Name, E-Mail-Adresse, Modell und Nachricht benötigen wir für eine Antwort; ohne sie können wir Ihre Anfrage nicht bearbeiten.</p>
<ul>
<li>Zweck: Beantwortung Ihrer Anfrage nach Angebot, Muster oder Information, Übermittlung eines Angebots und gegebenenfalls Vorbereitung eines Vertrags. Rechtsgrundlage: vorvertragliche Maßnahmen auf Ihre Anfrage (Art. 6 Abs. 1 lit. b DSGVO).</li>
<li>Zweck: kaufmännische Nachverfolgung Ihrer Anfrage und Information über Produkte des Sortiments mit Bezug zu Ihrer Tätigkeit an die von Ihnen genutzte geschäftliche Adresse. Rechtsgrundlage: berechtigtes Interesse (Art. 6 Abs. 1 lit. f DSGVO) am Aufbau von Geschäftsbeziehungen zwischen Unternehmen. Sie können dem jederzeit ohne Angabe von Gründen widersprechen, per E-Mail an {M}.</li>
</ul>
<h3>2.3 Anzeigeeinstellung</h3>
<p>Wenn Sie die Hell/Dunkel-Schaltfläche in der Kopfzeile nutzen, wird Ihre Wahl in Ihrem Browser unter dem Namen „ab-theme“ gespeichert. Sie enthält keine personenbezogenen Daten, bleibt auf Ihrem Gerät und wird nie an uns übermittelt. Siehe {a(ck, L["cookies"])}.</p>
<h3>2.4 Was wir nicht tun</h3>
<p>Die Website setzt keine Cookies und nutzt weder Reichweitenmessung noch Werbung, Social-Media-Plugins oder Schriften, Skripte oder Inhalte von Drittanbietern. Es gibt keine Benutzerkonten. Wir verkaufen Ihre Daten nicht. Es findet keine ausschließlich automatisierte Entscheidung einschließlich Profiling im Sinne von Art. 22 DSGVO statt.</p>
<h2>3. Speicherdauer</h2>
<ul>
<li>Anfragen ohne weiteren Verlauf: 3 Jahre ab dem letzten von Ihnen ausgehenden Kontakt, danach Löschung.</li>
<li>Anfragen, aus denen eine Geschäftsbeziehung entsteht: für die Dauer der Beziehung, danach Archivierung für die gesetzlich vorgeschriebenen Fristen (handels-, steuer- und beweisrechtliche Pflichten), danach Löschung.</li>
<li>Protokolle des Hosters: nach den Regeln von GitHub (siehe Abschnitt 2.1).</li>
</ul>
<h2>4. Empfänger</h2>
<ul>
<li>Befugte Mitarbeitende von {COMPANY}, die Ihre Anfrage und die Geschäftsbeziehung bearbeiten.</li>
<li>Der geschäftliche E-Mail-Anbieter der Gesellschaft, der Unternehmens-E-Mail-Dienst von NetEase in der Volksrepublik China, der das Postfach hostet.</li>
<li>GitHub, Inc., Hoster der Website, für die in Abschnitt 2.1 beschriebenen Verbindungsdaten.</li>
<li>Behörden und Gerichte, soweit gesetzlich vorgeschrieben.</li>
</ul>
<h2>5. Übermittlungen außerhalb des Europäischen Wirtschaftsraums</h2>
<ul>
<li>Hongkong: Da die Gesellschaft in Hongkong ansässig ist, wird Ihre E-Mail außerhalb des EWR empfangen und bearbeitet. Für Hongkong besteht kein Angemessenheitsbeschluss der Europäischen Kommission.</li>
<li>Volksrepublik China: Dort wird das Postfach der Gesellschaft gehostet. Für China besteht kein Angemessenheitsbeschluss.</li>
<li>Garantien für diese Übermittlungen (Art. 46 DSGVO): {t}</li>
<li>USA: GitHub gibt an, am EU-US-Datenschutzrahmen (Data Privacy Framework) teilzunehmen, für den ein Angemessenheitsbeschluss der Europäischen Kommission vom 10. Juli 2023 besteht, und die mit Durchführungsbeschluss (EU) 2021/914 erlassenen Standardvertragsklauseln zu verwenden.</li>
</ul>
<p>Informationen zu diesen Garantien erhalten Sie auf Anfrage an {M}.</p>
<h2>6. Ihre Rechte</h2>
<p>Unter den Voraussetzungen der DSGVO haben Sie folgende Rechte:</p>
<ul>
<li>Recht auf Auskunft (Art. 15);</li>
<li>Recht auf Berichtigung (Art. 16);</li>
<li>Recht auf Löschung (Art. 17);</li>
<li>Recht auf Einschränkung der Verarbeitung (Art. 18);</li>
<li>Recht auf Datenübertragbarkeit, wenn die Verarbeitung auf einem Vertrag oder Ihrer Einwilligung beruht und automatisiert erfolgt (Art. 20);</li>
<li>Recht auf Widerspruch gegen Verarbeitungen auf Grundlage unseres berechtigten Interesses sowie jederzeitiges Widerspruchsrecht ohne Angabe von Gründen gegen Direktwerbung (Art. 21);</li>
<li>Recht, eine Einwilligung jederzeit mit Wirkung für die Zukunft zu widerrufen, ohne dass die Rechtmäßigkeit der bis dahin erfolgten Verarbeitung berührt wird (Art. 7 Abs. 3). Die Website holt derzeit keine Einwilligung ein;</li>
<li>in Frankreich das Recht, Verfügungen über den Umgang mit Ihren Daten nach Ihrem Tod festzulegen (Art. 85 des französischen Datenschutzgesetzes).</li>
</ul>
<p>Zur Ausübung Ihrer Rechte schreiben Sie an {M} mit dem Betreff „Personenbezogene Daten“. Bei begründeten Zweifeln an Ihrer Identität können wir zusätzliche Informationen anfordern. Wir antworten innerhalb eines Monats nach Eingang des Antrags. Diese Frist kann wegen Komplexität oder Anzahl der Anträge um weitere zwei Monate verlängert werden; darüber informieren wir Sie innerhalb des ersten Monats (Art. 12 Abs. 3). Die Ausübung Ihrer Rechte ist unentgeltlich, außer bei offenkundig unbegründeten oder exzessiven Anträgen.</p>
<h2>7. Beschwerde bei einer Aufsichtsbehörde</h2>
<p>Sie können sich bei einer Aufsichtsbehörde beschweren, insbesondere in dem Mitgliedstaat Ihres gewöhnlichen Aufenthalts, Ihres Arbeitsplatzes oder des Orts des mutmaßlichen Verstoßes (Art. 77 DSGVO):</p>
<ul>
<li>Frankreich: Commission nationale de l’informatique et des libertés (CNIL), 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, {a(CNIL)};</li>
<li>Deutschland und andere Länder der EU und des EWR: Liste der Behörden auf der Website des Europäischen Datenschutzausschusses, {a(EDPB, "edpb.europa.eu")};</li>
<li>Vereinigtes Königreich: Information Commissioner’s Office (ICO), {a(ICO)}.</li>
</ul>
<h2>8. Änderungen dieser Erklärung</h2>
<p>Wir können diese Erklärung ändern, insbesondere wenn sich die Funktionsweise der Website ändert. Das Datum der letzten Aktualisierung steht oben auf der Seite.</p>
"""
    if lang == "es":
        return f"""
<p>Esta política explica cómo {COMPANY} trata los datos personales recibidos a través del sitio {DOMAIN}, de conformidad con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica 3/2018 de Protección de Datos Personales y garantía de los derechos digitales, la ley francesa n.º 78-17 de 6 de enero de 1978 y, para las personas situadas en el Reino Unido, el UK GDPR.</p>
<h2>1. Responsable del tratamiento</h2>
<ul>
<li>Responsable: {COMPANY}, {HOLDING}</li>
<li>Contacto para cualquier cuestión sobre sus datos: {M}</li>
<li>Delegado de protección de datos (DPD), si la sociedad lo ha designado: {t}</li>
<li>Representante en la Unión Europea (artículo 27 del RGPD) y, en su caso, en el Reino Unido (artículo 27 del UK GDPR): {t}</li>
</ul>
<h2>2. Datos tratados, finalidades y bases jurídicas</h2>
<h3>2.1 Navegación por el Sitio</h3>
<p>Cuando visita el Sitio, su navegador transmite al proveedor de alojamiento, GitHub, datos técnicos de conexión: dirección IP, fecha y hora, página solicitada, página de procedencia y tipo de navegador y de sistema. Según la documentación de GitHub Pages ({a(GH_PAGES_DOC, "docs.github.com")}), la dirección IP de los visitantes se registra y se conserva por motivos de seguridad, haya iniciado sesión en GitHub o no. No tenemos acceso a estos registros ni recibimos estadísticas de visitas.</p>
<ul>
<li>Finalidad: poner el Sitio a disposición y garantizar su seguridad.</li>
<li>Base jurídica: interés legítimo (artículo 6.1.f del RGPD) en ofrecer un sitio fiable y seguro.</li>
<li>Plazo de conservación: el que fija GitHub en su {a(GH_PRIVACY, "declaración de privacidad")}.</li>
</ul>
<h3>2.2 Solicitudes de presupuesto y contacto</h3>
<p>El formulario «Solicitar un presupuesto» no envía nada a un servidor ni guarda nada en el Sitio. Una vez completados los campos obligatorios, abre su aplicación de correo con un mensaje predefinido dirigido a {M}. El correo solo se envía si usted lo envía. Lo mismo ocurre si nos escribe directamente.</p>
<p>Datos que recibimos: su nombre, su dirección de correo, el nombre de su empresa (opcional), el modelo elegido, su mensaje, la información que añada usted mismo (firma, teléfono, etc.) y los metadatos del correo (fecha, dirección de envío). El nombre, el correo, el modelo y el mensaje son necesarios para responderle; sin ellos no podemos tramitar su solicitud.</p>
<ul>
<li>Finalidad: responder a su solicitud de presupuesto, muestra o información, enviarle una propuesta y, en su caso, preparar un contrato. Base jurídica: aplicación de medidas precontractuales a petición suya (artículo 6.1.b del RGPD).</li>
<li>Finalidad: hacer el seguimiento comercial de su solicitud e informarle, en la dirección profesional que haya utilizado, de productos de la gama relacionados con su actividad. Base jurídica: interés legítimo (artículo 6.1.f del RGPD) en desarrollar relaciones comerciales entre empresas. Puede oponerse en cualquier momento, sin justificación, escribiendo a {M}.</li>
</ul>
<h3>2.3 Preferencia de visualización</h3>
<p>Si utiliza el botón claro/oscuro de la cabecera, su elección se guarda en su navegador con el nombre «ab-theme». No contiene datos personales, permanece en su dispositivo y nunca se nos envía. Consulte la {a(ck, L["cookies"].lower())}.</p>
<h3>2.4 Lo que no hacemos</h3>
<p>El Sitio no instala cookies ni utiliza herramientas de medición de audiencia, publicidad, complementos de redes sociales ni fuentes, scripts o contenidos cargados desde servicios de terceros. No tiene cuentas de usuario. No vendemos sus datos. No se adoptan decisiones basadas únicamente en el tratamiento automatizado, incluida la elaboración de perfiles, en el sentido del artículo 22 del RGPD.</p>
<h2>3. Plazos de conservación</h2>
<ul>
<li>Solicitudes que no prosperan: 3 años desde el último contacto iniciado por usted; después, supresión.</li>
<li>Solicitudes que dan lugar a una relación comercial: mientras dure la relación y, después, bloqueadas durante los plazos exigidos por la ley (obligaciones contables, fiscales y de prueba); después, supresión.</li>
<li>Registros del proveedor de alojamiento: según la política de GitHub (véase el apartado 2.1).</li>
</ul>
<h2>4. Destinatarios</h2>
<ul>
<li>El personal autorizado de {COMPANY} que gestiona su solicitud y la relación comercial.</li>
<li>El proveedor de correo profesional de la sociedad, el servicio de correo empresarial de NetEase en la República Popular China, que aloja el buzón.</li>
<li>GitHub, Inc., proveedor de alojamiento del Sitio, para los datos de conexión descritos en el apartado 2.1.</li>
<li>Las autoridades administrativas o judiciales, cuando lo exija la ley.</li>
</ul>
<h2>5. Transferencias fuera del Espacio Económico Europeo</h2>
<ul>
<li>Hong Kong: la sociedad está establecida en Hong Kong, por lo que su correo se recibe y se trata fuera del EEE. Hong Kong no cuenta con una decisión de adecuación de la Comisión Europea.</li>
<li>República Popular China: allí se aloja el buzón de la sociedad. China no cuenta con una decisión de adecuación.</li>
<li>Garantías aplicadas a estas transferencias (artículo 46 del RGPD): {t}</li>
<li>Estados Unidos: GitHub indica que se adhiere al Marco de Privacidad de Datos UE-EE. UU. (Data Privacy Framework), objeto de una decisión de adecuación de la Comisión Europea de 10 de julio de 2023, y que utiliza las cláusulas contractuales tipo adoptadas por la Decisión de Ejecución (UE) 2021/914.</li>
</ul>
<p>Puede obtener información sobre estas garantías escribiendo a {M}.</p>
<h2>6. Sus derechos</h2>
<p>En las condiciones previstas en el RGPD, usted tiene los siguientes derechos:</p>
<ul>
<li>derecho de acceso a sus datos (artículo 15);</li>
<li>derecho de rectificación (artículo 16);</li>
<li>derecho de supresión (artículo 17);</li>
<li>derecho a la limitación del tratamiento (artículo 18);</li>
<li>derecho a la portabilidad de los datos, cuando el tratamiento se base en un contrato o en su consentimiento y se efectúe por medios automatizados (artículo 20);</li>
<li>derecho de oposición al tratamiento basado en nuestro interés legítimo, y derecho a oponerse en cualquier momento, sin justificación, a la mercadotecnia directa (artículo 21);</li>
<li>derecho a retirar su consentimiento en cualquier momento cuando el tratamiento se base en él, sin que ello afecte a la licitud del tratamiento anterior a la retirada (artículo 7.3). El Sitio no recaba actualmente ningún consentimiento;</li>
<li>en Francia, derecho a establecer directrices sobre el destino de sus datos tras su fallecimiento (artículo 85 de la ley francesa de protección de datos).</li>
</ul>
<p>Para ejercer sus derechos, escriba a {M} indicando «Datos personales» en el asunto. Si tenemos dudas razonables sobre su identidad, podemos solicitarle información adicional. Respondemos en el plazo de un mes desde la recepción de la solicitud. Este plazo puede prorrogarse otros dos meses en función de la complejidad o del número de solicitudes; en tal caso se lo comunicaremos dentro del primer mes (artículo 12.3). El ejercicio de sus derechos es gratuito, salvo solicitudes manifiestamente infundadas o excesivas.</p>
<h2>7. Reclamación ante una autoridad de control</h2>
<p>Puede presentar una reclamación ante una autoridad de control, en particular en el Estado miembro de su residencia habitual, de su lugar de trabajo o del lugar de la supuesta infracción (artículo 77 del RGPD):</p>
<ul>
<li>Francia: Commission nationale de l’informatique et des libertés (CNIL), 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, {a(CNIL)};</li>
<li>España y otros países de la UE y del EEE: lista de autoridades en el sitio del Comité Europeo de Protección de Datos, {a(EDPB, "edpb.europa.eu")};</li>
<li>Reino Unido: Information Commissioner’s Office (ICO), {a(ICO)}.</li>
</ul>
<h2>8. Cambios en esta política</h2>
<p>Podemos modificar esta política, en particular si cambia el funcionamiento del Sitio. La fecha de la última actualización figura al inicio de la página.</p>
"""
    # zh
    return f"""
<p>本政策说明 {COMPANY} 如何依照欧盟《通用数据保护条例》（GDPR，第 2016/679 号条例）、法国 1978 年 1 月 6 日《信息与自由法》，以及针对英国境内人士的 UK GDPR，处理通过网站 {DOMAIN} 收到的个人数据。</p>
<h2>1. 数据控制者</h2>
<ul>
<li>数据控制者：{COMPANY}，{HOLDING}</li>
<li>个人数据相关问题联系邮箱：{M}</li>
<li>数据保护官（DPO，如公司已指定）：{t}</li>
<li>欧盟代表（GDPR 第 27 条）及英国代表（如适用，UK GDPR 第 27 条）：{t}</li>
</ul>
<h2>2. 处理的数据、目的和法律依据</h2>
<h3>2.1 浏览本站</h3>
<p>您访问本站时，浏览器会向托管方 GitHub 发送技术连接数据：IP 地址、日期和时间、所请求的页面、来源页面，以及浏览器和系统类型。根据 GitHub Pages 文档（{a(GH_PAGES_DOC, "docs.github.com")}），无论访问者是否登录 GitHub，其 IP 地址都会出于安全目的被记录和保存。我们无法查看这些日志，也不接收任何访问统计。</p>
<ul>
<li>目的：提供本站并保障其安全。</li>
<li>法律依据：正当利益（GDPR 第 6 条第 1 款 f 项），即提供可靠、安全的网站。</li>
<li>保存期限：由 GitHub 在其{a(GH_PRIVACY, "隐私声明")}中规定。</li>
</ul>
<h3>2.2 报价请求和联系</h3>
<p>“索取报价”表单不会向任何服务器发送数据，也不在本站保存任何内容。填完必填项后，它会打开您的邮件应用，生成一封发往 {M} 的邮件草稿。只有您本人点击发送，邮件才会寄出。您直接给我们写信时也是如此。</p>
<p>我们收到的数据：您的姓名、邮箱、公司名称（选填）、所选型号、留言，您自行添加的信息（签名、电话等），以及邮件元数据（日期、发件地址）。回复您需要姓名、邮箱、型号和留言；缺少这些信息，我们无法处理您的请求。</p>
<ul>
<li>目的：回复您的报价、样品或信息请求，向您发送方案，并在适用时准备合同。法律依据：应您的请求在订立合同前采取的步骤（GDPR 第 6 条第 1 款 b 项）。</li>
<li>目的：对您的请求进行商务跟进，并通过您使用的工作邮箱，向您介绍与您业务相关的系列产品。法律依据：正当利益（GDPR 第 6 条第 1 款 f 项），即发展企业之间的商业关系。您可以随时写信至 {M} 表示反对，无需说明理由。</li>
</ul>
<h3>2.3 显示偏好</h3>
<p>如果您使用页眉的浅色/深色按钮，您的选择会以“ab-theme”为名保存在浏览器中。它不含个人数据，只保存在您的设备上，不会发送给我们。详见{a(ck, L["cookies"])}。</p>
<h3>2.4 我们不做的事</h3>
<p>本站不设置 cookie，不使用访问统计、广告、社交媒体插件，也不从第三方服务加载字体、脚本或内容。本站没有用户账户。我们不出售您的数据。我们不会对您作出 GDPR 第 22 条所指的完全基于自动化处理（包括用户画像）的决定。</p>
<h2>3. 保存期限</h2>
<ul>
<li>未达成合作的请求：自您最后一次主动联系我们起保存 3 年，之后删除。</li>
<li>达成商业合作的请求：在合作期间保存，之后按法律规定的期限（会计、税务和证据义务）归档，期满后删除。</li>
<li>托管方日志：按 GitHub 的政策（见第 2.1 节）。</li>
</ul>
<h2>4. 数据接收方</h2>
<ul>
<li>{COMPANY} 负责处理您的请求和商业关系的授权人员。</li>
<li>公司的企业邮箱服务商：位于中华人民共和国的网易企业邮箱，邮箱托管于该服务。</li>
<li>本站托管方 GitHub, Inc.，涉及第 2.1 节所述的连接数据。</li>
<li>法律要求时的行政或司法机关。</li>
</ul>
<h2>5. 向欧洲经济区以外传输</h2>
<ul>
<li>香港：公司设立于香港，因此您的邮件在欧洲经济区以外接收和处理。欧盟委员会未就香港作出充分性认定。</li>
<li>中华人民共和国：公司邮箱托管于中国内地。欧盟委员会未就中国作出充分性认定。</li>
<li>上述传输采用的保障措施（GDPR 第 46 条）：{t}</li>
<li>美国：GitHub 表示其遵守欧盟—美国数据隐私框架（Data Privacy Framework，欧盟委员会已于 2023 年 7 月 10 日就该框架作出充分性认定），并使用欧盟委员会第 (EU) 2021/914 号实施决定通过的标准合同条款。</li>
</ul>
<p>如需了解这些保障措施，请写信至 {M}。</p>
<h2>6. 您的权利</h2>
<p>在 GDPR 规定的条件下，您享有以下权利：</p>
<ul>
<li>查阅权（第 15 条）；</li>
<li>更正权（第 16 条）；</li>
<li>删除权（第 17 条）；</li>
<li>限制处理权（第 18 条）；</li>
<li>数据可携权，适用于基于合同或您的同意、以自动化方式进行的处理（第 20 条）；</li>
<li>反对基于我们正当利益的处理的权利，以及随时无需理由反对直接营销的权利（第 21 条）；</li>
<li>处理基于同意时，随时撤回同意的权利，撤回不影响撤回前处理的合法性（第 7 条第 3 款）。本站目前不收集任何同意；</li>
<li>在法国，就您身故后个人数据的处理作出指示的权利（法国《信息与自由法》第 85 条）。</li>
</ul>
<p>行使上述权利，请写信至 {M}，邮件主题注明“个人数据”。如对您的身份有合理怀疑，我们可能要求您补充信息。我们会在收到请求后一个月内答复。考虑到请求的复杂程度或数量，该期限可再延长两个月，届时我们会在第一个月内通知您（第 12 条第 3 款）。行使权利免费，明显无根据或过度的请求除外。</p>
<h2>7. 向监管机构投诉</h2>
<p>您可以向监管机构投诉，特别是您惯常居住地、工作地或涉嫌违规发生地所在成员国的监管机构（GDPR 第 77 条）：</p>
<ul>
<li>法国：法国国家信息与自由委员会（CNIL），3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07，{a(CNIL)}；</li>
<li>其他欧盟及欧洲经济区国家：监管机构名单见欧洲数据保护委员会网站 {a(EDPB, "edpb.europa.eu")}；</li>
<li>英国：信息专员办公室（ICO），{a(ICO)}。</li>
</ul>
<h2>8. 本政策的变更</h2>
<p>我们可能修改本政策，特别是在本站运作方式发生变化时。最后更新日期显示在页面顶部。</p>
"""


# ---------------------------------------------------------------------------
# Cookie policy (ePrivacy art. 5(3); French Data Protection Act art. 82; CNIL guidelines)
# ---------------------------------------------------------------------------

COOKIE_TABLE = {
    "fr": (("Nom", "Type", "Finalité", "Catégorie", "Durée"),
           ("ab-theme", "Stockage local du navigateur (localStorage)",
            "Mémoriser le choix d’affichage clair ou sombre fait avec le bouton de l’en-tête. Valeur : « light » ou « dark ». Créé uniquement si vous cliquez sur ce bouton ; jamais transmis à un serveur.",
            "Strictement nécessaire (personnalisation de l’interface demandée par l’utilisateur), exempté de consentement",
            "Jusqu’à ce que vous le supprimiez ; aucune date d’expiration n’est définie")),
    "en": (("Name", "Type", "Purpose", "Category", "Duration"),
           ("ab-theme", "Browser local storage (localStorage)",
            "Remembers the light or dark display you chose with the button in the header. Value: “light” or “dark”. Created only if you click that button; never sent to a server.",
            "Strictly necessary (interface personalisation requested by the user), exempt from consent",
            "Until you delete it; no expiry date is set")),
    "de": (("Name", "Art", "Zweck", "Kategorie", "Dauer"),
           ("ab-theme", "Lokaler Browserspeicher (localStorage)",
            "Speichert die mit der Schaltfläche in der Kopfzeile gewählte helle oder dunkle Darstellung. Wert: „light“ oder „dark“. Wird nur angelegt, wenn Sie die Schaltfläche anklicken; wird nie an einen Server übermittelt.",
            "Unbedingt erforderlich (vom Nutzer gewünschte Anpassung der Oberfläche), einwilligungsfrei",
            "Bis Sie ihn löschen; es ist kein Ablaufdatum gesetzt")),
    "es": (("Nombre", "Tipo", "Finalidad", "Categoría", "Duración"),
           ("ab-theme", "Almacenamiento local del navegador (localStorage)",
            "Recuerda la visualización clara u oscura elegida con el botón de la cabecera. Valor: «light» o «dark». Solo se crea si pulsa ese botón; nunca se envía a un servidor.",
            "Estrictamente necesario (personalización de la interfaz solicitada por el usuario), exento de consentimiento",
            "Hasta que lo elimine; no tiene fecha de caducidad")),
    "zh": (("名称", "类型", "用途", "类别", "有效期"),
           ("ab-theme", "浏览器本地存储（localStorage）",
            "记住您通过页眉按钮选择的浅色或深色显示。取值为“light”或“dark”。只有点击该按钮时才会创建，从不发送到服务器。",
            "严格必要（用户主动要求的界面个性化设置），无需征得同意",
            "直到您将其删除；未设置到期日")),
}


def cookie_table(lang: str) -> str:
    head, row = COOKIE_TABLE[lang]
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    td = "".join(f"<td><code>{c}</code></td>" if i == 0 else f"<td>{c}</td>" for i, c in enumerate(row))
    return f'<div class="legal-table-wrap" tabindex="0"><table class="legal-table"><thead><tr>{th}</tr></thead><tbody><tr>{td}</tr></tbody></table></div>'


def cookies_body(lang: str) -> str:
    L = LABELS[lang]
    pv = FILES["privacy"]
    tbl = cookie_table(lang)
    if lang == "fr":
        return f"""
<h2>1. En résumé</h2>
<p>Le site {DOMAIN} ne dépose aucun cookie et n’utilise aucun traceur de mesure d’audience, de publicité ou de réseau social. Il utilise un seul élément de stockage dans votre navigateur, strictement nécessaire, pour mémoriser votre choix d’affichage clair ou sombre. Aucun bandeau de consentement n’est donc affiché.</p>
<h2>2. Ce que nous avons vérifié</h2>
<p>Le 8 décembre 2026, toutes les pages du Site ont été chargées et testées dans un navigateur : aucun cookie n’a été créé, le stockage de session (sessionStorage) n’est pas utilisé, et aucune requête n’est adressée à un domaine tiers. Les polices et les images sont servies par le Site lui-même. Les réponses de l’hébergeur GitHub Pages ne déposent pas de cookie.</p>
<h2>3. Liste des éléments stockés</h2>
{tbl}
<h2>4. Pourquoi aucun consentement n’est demandé</h2>
<p>L’article 82 de la loi « Informatique et Libertés », qui transpose l’article 5, paragraphe 3, de la directive 2002/58/CE (« ePrivacy »), dispense de consentement les traceurs strictement nécessaires à la fourniture d’un service expressément demandé par l’utilisateur. Les lignes directrices de la CNIL (délibération n° 2020-091 du 17 septembre 2020) citent parmi ces traceurs ceux qui conservent le choix de l’utilisateur en matière de personnalisation de l’interface. La clé « ab-theme » n’est créée que lorsque vous demandez un changement d’affichage, et elle sert uniquement à le conserver.</p>
<p>Si nous ajoutions un jour un traceur soumis à consentement, nous vous demanderions votre accord avant tout dépôt, avec des boutons « Accepter » et « Refuser » présentés de la même manière, et nous mettrions cette page à jour.</p>
<h2>5. Comment supprimer ou bloquer ce stockage</h2>
<ul>
<li>Cliquer à nouveau sur le bouton clair/sombre modifie la valeur enregistrée.</li>
<li>Pour la supprimer, effacez les données du site {DOMAIN} dans les paramètres de votre navigateur (rubrique « Cookies et données de site » ou équivalent). La navigation privée l’efface à la fermeture de la fenêtre.</li>
<li>Si vous bloquez le stockage local, le Site fonctionne normalement ; l’affichage suit alors le réglage clair ou sombre de votre système.</li>
</ul>
<h2>6. Hébergement et contact</h2>
<p>Les données de connexion traitées par l’hébergeur sont décrites dans la {a(pv, L["privacy"].lower())}. Pour toute question : {M}.</p>
"""
    if lang == "en":
        return f"""
<h2>1. Summary</h2>
<p>The website {DOMAIN} sets no cookies and uses no audience measurement, advertising or social media trackers. It uses a single, strictly necessary item of browser storage to remember whether you chose the light or dark display. No consent banner is therefore shown.</p>
<h2>2. What we checked</h2>
<p>On 8 December 2026, every page of the Site was loaded and tested in a browser: no cookie was created, session storage (sessionStorage) is not used, and no request is made to a third-party domain. Fonts and images are served by the Site itself. Responses from the host, GitHub Pages, do not set cookies.</p>
<h2>3. Items stored</h2>
{tbl}
<h2>4. Why no consent is requested</h2>
<p>Article 82 of the French Data Protection Act, which transposes Article 5(3) of Directive 2002/58/EC (the “ePrivacy Directive”), exempts from consent any storage that is strictly necessary to provide a service expressly requested by the user. The CNIL guidelines (deliberation no. 2020-091 of 17 September 2020) list among such trackers those that keep the user’s choice of interface personalisation. The “ab-theme” key is created only when you ask for a change of display, and is used only to keep it.</p>
<p>If we ever add a tracker that requires consent, we will ask for your agreement before anything is stored, with “Accept” and “Refuse” buttons presented in the same way, and we will update this page.</p>
<h2>5. How to delete or block this storage</h2>
<ul>
<li>Clicking the light/dark button again changes the stored value.</li>
<li>To delete it, clear the site data for {DOMAIN} in your browser settings (“Cookies and site data” or similar). Private browsing clears it when you close the window.</li>
<li>If you block local storage, the Site works normally; the display then follows your system’s light or dark setting.</li>
</ul>
<h2>6. Hosting and contact</h2>
<p>Connection data processed by the host is described in the {a(pv, L["privacy"].lower())}. For any question: {M}.</p>
"""
    if lang == "de":
        return f"""
<h2>1. Zusammenfassung</h2>
<p>Die Website {DOMAIN} setzt keine Cookies und nutzt keine Tracker zur Reichweitenmessung, für Werbung oder soziale Netzwerke. Sie verwendet einen einzigen, unbedingt erforderlichen Eintrag im Browserspeicher, um Ihre Wahl zwischen heller und dunkler Darstellung zu speichern. Deshalb wird kein Einwilligungsbanner angezeigt.</p>
<h2>2. Was wir geprüft haben</h2>
<p>Am 8. Dezember 2026 wurden alle Seiten der Website in einem Browser geladen und geprüft: Es wurde kein Cookie angelegt, der Sitzungsspeicher (sessionStorage) wird nicht genutzt, und es werden keine Anfragen an Domains Dritter gestellt. Schriften und Bilder liefert die Website selbst aus. Die Antworten des Hosters GitHub Pages setzen keine Cookies.</p>
<h2>3. Gespeicherte Einträge</h2>
{tbl}
<h2>4. Warum keine Einwilligung eingeholt wird</h2>
<p>Nach Art. 5 Abs. 3 der Richtlinie 2002/58/EG („ePrivacy-Richtlinie“), in Deutschland umgesetzt durch § 25 Abs. 2 Nr. 2 TDDDG und in Frankreich durch Art. 82 des Datenschutzgesetzes, ist keine Einwilligung nötig, wenn die Speicherung unbedingt erforderlich ist, um einen vom Nutzer ausdrücklich gewünschten Dienst bereitzustellen. Die Leitlinien der französischen Datenschutzbehörde CNIL (Beschluss Nr. 2020-091 vom 17. September 2020) nennen hierzu ausdrücklich die Speicherung der vom Nutzer gewählten Anpassung der Oberfläche. Der Schlüssel „ab-theme“ wird nur angelegt, wenn Sie eine andere Darstellung wählen, und dient nur dazu, diese zu speichern.</p>
<p>Sollten wir künftig einen einwilligungspflichtigen Tracker einsetzen, fragen wir Sie vorher, mit gleichwertig gestalteten Schaltflächen „Akzeptieren“ und „Ablehnen“, und aktualisieren diese Seite.</p>
<h2>5. Löschen oder Blockieren</h2>
<ul>
<li>Ein erneuter Klick auf die Hell/Dunkel-Schaltfläche ändert den gespeicherten Wert.</li>
<li>Zum Löschen entfernen Sie die Websitedaten von {DOMAIN} in den Einstellungen Ihres Browsers („Cookies und Websitedaten“ o. Ä.). Im privaten Modus wird der Eintrag beim Schließen des Fensters gelöscht.</li>
<li>Wenn Sie den lokalen Speicher blockieren, funktioniert die Website normal; die Darstellung folgt dann der hellen oder dunklen Einstellung Ihres Systems.</li>
</ul>
<h2>6. Hosting und Kontakt</h2>
<p>Die vom Hoster verarbeiteten Verbindungsdaten sind in der {a(pv, L["privacy"])} beschrieben. Bei Fragen: {M}.</p>
"""
    if lang == "es":
        return f"""
<h2>1. Resumen</h2>
<p>El sitio {DOMAIN} no instala cookies ni utiliza rastreadores de medición de audiencia, publicidad o redes sociales. Utiliza un único elemento de almacenamiento en su navegador, estrictamente necesario, para recordar si eligió la visualización clara u oscura. Por eso no se muestra ningún banner de consentimiento.</p>
<h2>2. Qué hemos comprobado</h2>
<p>El 8 de diciembre de 2026 se cargaron y comprobaron en un navegador todas las páginas del Sitio: no se creó ninguna cookie, no se utiliza el almacenamiento de sesión (sessionStorage) y no se realiza ninguna petición a dominios de terceros. Las fuentes y las imágenes las sirve el propio Sitio. Las respuestas del proveedor de alojamiento, GitHub Pages, no instalan cookies.</p>
<h2>3. Elementos almacenados</h2>
{tbl}
<h2>4. Por qué no se solicita consentimiento</h2>
<p>El artículo 5.3 de la Directiva 2002/58/CE («ePrivacy»), incorporado en España por el artículo 22.2 de la LSSI y en Francia por el artículo 82 de la ley de protección de datos, exime de consentimiento el almacenamiento estrictamente necesario para prestar un servicio expresamente solicitado por el usuario. Las directrices de la autoridad francesa CNIL (deliberación n.º 2020-091, de 17 de septiembre de 2020) y la guía de la AEPD sobre cookies citan entre estos casos los que conservan la personalización de la interfaz elegida por el usuario. La clave «ab-theme» solo se crea cuando usted pide un cambio de visualización y solo sirve para conservarlo.</p>
<p>Si en el futuro añadiéramos un rastreador sujeto a consentimiento, le pediríamos su autorización antes de instalarlo, con botones «Aceptar» y «Rechazar» presentados de la misma forma, y actualizaríamos esta página.</p>
<h2>5. Cómo eliminar o bloquear este almacenamiento</h2>
<ul>
<li>Al pulsar de nuevo el botón claro/oscuro cambia el valor guardado.</li>
<li>Para eliminarlo, borre los datos del sitio {DOMAIN} en la configuración de su navegador («Cookies y datos de sitios» o similar). La navegación privada lo borra al cerrar la ventana.</li>
<li>Si bloquea el almacenamiento local, el Sitio funciona con normalidad; la visualización seguirá entonces el ajuste claro u oscuro de su sistema.</li>
</ul>
<h2>6. Alojamiento y contacto</h2>
<p>Los datos de conexión que trata el proveedor de alojamiento se describen en la {a(pv, L["privacy"].lower())}. Para cualquier consulta: {M}.</p>
"""
    return f"""
<h2>1. 概要</h2>
<p>网站 {DOMAIN} 不设置任何 cookie，也不使用访问统计、广告或社交媒体追踪工具。本站只在您的浏览器中使用一项严格必要的存储，用来记住您选择的浅色或深色显示。因此本站不显示 cookie 同意横幅。</p>
<h2>2. 我们核查了什么</h2>
<p>2026 年 12 月 8 日，我们在浏览器中逐一加载并检查了本站全部页面：没有创建任何 cookie，没有使用会话存储（sessionStorage），也没有向任何第三方域名发出请求。字体和图片都由本站自行提供。托管方 GitHub Pages 的响应也不设置 cookie。</p>
<h2>3. 存储项目清单</h2>
{tbl}
<h2>4. 为什么无需征得同意</h2>
<p>法国《信息与自由法》第 82 条转化了欧盟第 2002/58/EC 号指令（“ePrivacy 指令”）第 5 条第 3 款，规定为提供用户明确要求的服务所严格必要的存储无需征得同意。法国国家信息与自由委员会（CNIL）指引（2020 年 9 月 17 日第 2020-091 号决议）明确将保存用户界面个性化选择的追踪器列为此类豁免情形。“ab-theme”只在您要求切换显示时创建，且只用于保存该选择。</p>
<p>如果今后本站加入需要同意的追踪工具，我们会在存储前征求您的同意，“接受”和“拒绝”按钮将同样醒目，并会更新本页。</p>
<h2>5. 如何删除或阻止该存储</h2>
<ul>
<li>再次点击浅色/深色按钮会改变已保存的值。</li>
<li>如需删除，请在浏览器设置中清除 {DOMAIN} 的网站数据（“Cookie 和网站数据”或类似选项）。使用无痕模式时，关闭窗口即会清除。</li>
<li>如果您阻止本地存储，本站仍可正常使用，显示方式将跟随系统的浅色或深色设置。</li>
</ul>
<h2>6. 托管与联系</h2>
<p>托管方处理的连接数据见{a(pv, L["privacy"])}。如有疑问，请联系 {M}。</p>
"""


# ---------------------------------------------------------------------------
# Terms of use
# ---------------------------------------------------------------------------


def terms_body(lang: str) -> str:
    t = TODO
    L = LABELS[lang]
    lg, pv, ck = FILES["legal"], FILES["privacy"], FILES["cookies"]
    if lang == "fr":
        return f"""
<h2>1. Objet</h2>
<p>Les présentes conditions régissent l’utilisation du site {DOMAIN} (le « Site »), édité par {COMPANY} (voir les {a(lg, L["legal"].lower())}). En utilisant le Site, vous acceptez les présentes conditions.</p>
<h2>2. Un site d’information destiné aux professionnels</h2>
<p>Le Site présente les produits de la marque AuraBridge à des professionnels : distributeurs, grossistes, établissements de soins de beauté et acheteurs professionnels. Il ne permet ni la vente en ligne ni la création de compte, et n’est pas destiné à la vente aux consommateurs.</p>
<h2>3. Absence d’offre contractuelle</h2>
<p>Les informations publiées sur le Site sont fournies à titre indicatif. Elles ne constituent pas une offre de contracter au sens de l’article 1114 du Code civil. Les prix, quantités minimales, délais, spécifications, emballages et conditions de vente sont exclusivement fixés par un devis écrit et un contrat conclu entre les parties. La gamme et les caractéristiques des produits peuvent évoluer sans préavis.</p>
<h2>4. Informations et images des produits</h2>
<p>Les photographies et illustrations sont non contractuelles. La couleur, la finition, les accessoires et l’emballage des produits livrés peuvent différer de ceux présentés. Les caractéristiques techniques sont données à titre indicatif et sont confirmées dans le devis.</p>
<h2>5. Propriété intellectuelle</h2>
<p>Les contenus du Site sont protégés (voir les {a(lg, L["legal"].lower())}). Vous pouvez consulter le Site et en imprimer des extraits pour évaluer nos produits dans le cadre de votre activité. Toute autre réutilisation requiert notre autorisation écrite préalable.</p>
<h2>6. Utilisation du Site</h2>
<p>Vous vous engagez à ne pas porter atteinte au fonctionnement ou à la sécurité du Site, à ne pas en extraire le contenu de manière automatisée et massive, et à ne pas envoyer de demandes trompeuses ou au nom d’un tiers sans son accord.</p>
<h2>7. Responsabilité</h2>
<p>Nous veillons à l’exactitude des informations publiées sans pouvoir garantir qu’elles sont complètes, exemptes d’erreurs ou à jour. Le Site peut être interrompu, notamment pour maintenance ou en raison de l’hébergeur. Dans les limites autorisées par la loi, {COMPANY} ne saurait être tenue responsable des dommages indirects résultant de l’utilisation du Site ou de l’impossibilité d’y accéder. Aucune disposition des présentes n’exclut ni ne limite la responsabilité en cas de dol ou de faute lourde, de dommage corporel, ni toute autre responsabilité qui ne peut être exclue ou limitée en vertu de la loi applicable.</p>
<h2>8. Liens externes</h2>
<p>Le Site contient des liens vers des sites tiers (par exemple le site du groupe, GitHub ou la CNIL). Nous ne contrôlons pas ces sites et ne sommes pas responsables de leur contenu ni de leurs pratiques en matière de données personnelles.</p>
<h2>9. Données personnelles et cookies</h2>
<p>Voir la {a(pv, L["privacy"].lower())} et la {a(ck, L["cookies"].lower())}.</p>
<h2>10. Modification des conditions</h2>
<p>Nous pouvons modifier les présentes conditions à tout moment. La version applicable est celle en ligne au moment de votre visite ; la date de dernière mise à jour figure en haut de la page.</p>
<h2>11. Droit applicable et juridiction compétente</h2>
<p>Droit applicable et juridiction compétente : {t}</p>
"""
    if lang == "en":
        return f"""
<h2>1. Purpose</h2>
<p>These terms govern the use of the website {DOMAIN} (the “Site”), published by {COMPANY} (see the {a(lg, L["legal"].lower())}). By using the Site, you accept these terms.</p>
<h2>2. An information website for businesses</h2>
<p>The Site presents AuraBridge products to businesses: distributors, wholesalers, beauty and care businesses, and professional buyers. It offers no online sales and no user accounts, and is not intended for sales to consumers.</p>
<h2>3. No contractual offer</h2>
<p>Information on the Site is provided for guidance only. It does not constitute an offer to enter into a contract. Prices, minimum order quantities, lead times, specifications, packaging and terms of sale are set only in a written quotation and a contract between the parties. The range and product features may change without notice.</p>
<h2>4. Product information and images</h2>
<p>Photographs and illustrations are for reference only. The colour, finish, accessories and packaging of delivered products may differ from those shown. Technical specifications are indicative and are confirmed in the quotation.</p>
<h2>5. Intellectual property</h2>
<p>The content of the Site is protected (see the {a(lg, L["legal"].lower())}). You may view the Site and print extracts to evaluate our products for your business. Any other reuse requires our prior written permission.</p>
<h2>6. Use of the Site</h2>
<p>You agree not to interfere with the operation or security of the Site, not to extract its content by automated means on a large scale, and not to send misleading requests or requests on behalf of someone else without their consent.</p>
<h2>7. Liability</h2>
<p>We take care that the information published is accurate, but cannot guarantee that it is complete, error-free or up to date. The Site may be interrupted, for example for maintenance or because of the host. To the extent permitted by law, {COMPANY} is not liable for indirect loss arising from use of the Site or inability to access it. Nothing in these terms excludes or limits liability for fraud or gross negligence, for death or personal injury, or any other liability that cannot be excluded or limited under applicable law.</p>
<h2>8. External links</h2>
<p>The Site contains links to third-party websites (for example the group website, GitHub or the CNIL). We do not control these websites and are not responsible for their content or their personal data practices.</p>
<h2>9. Personal data and cookies</h2>
<p>See the {a(pv, L["privacy"].lower())} and the {a(ck, L["cookies"].lower())}.</p>
<h2>10. Changes to these terms</h2>
<p>We may change these terms at any time. The version that applies is the one online when you visit; the date of the last update is shown at the top of the page.</p>
<h2>11. Governing law and jurisdiction</h2>
<p>Governing law and competent courts: {t}</p>
"""
    if lang == "de":
        return f"""
<h2>1. Gegenstand</h2>
<p>Diese Bedingungen regeln die Nutzung der Website {DOMAIN} (die „Website“), betrieben von {COMPANY} (siehe {a(lg, L["legal"])}). Mit der Nutzung der Website erkennen Sie diese Bedingungen an.</p>
<h2>2. Eine Informationswebsite für Unternehmen</h2>
<p>Die Website stellt Produkte der Marke AuraBridge für Unternehmen vor: Distributoren, Großhändler, Kosmetik- und Pflegebetriebe sowie gewerbliche Einkäufer. Sie bietet weder Online-Verkauf noch Benutzerkonten und richtet sich nicht an Verbraucher.</p>
<h2>3. Kein verbindliches Angebot</h2>
<p>Die Informationen auf der Website dienen nur der Orientierung. Sie stellen kein Angebot zum Abschluss eines Vertrags dar, sondern allenfalls eine Aufforderung zur Abgabe eines Angebots. Preise, Mindestabnahmemengen, Lieferzeiten, Spezifikationen, Verpackung und Verkaufsbedingungen werden ausschließlich in einem schriftlichen Angebot und einem Vertrag zwischen den Parteien festgelegt. Sortiment und Produktmerkmale können sich ohne Ankündigung ändern.</p>
<h2>4. Produktinformationen und Bilder</h2>
<p>Fotos und Abbildungen sind unverbindlich. Farbe, Ausführung, Zubehör und Verpackung der gelieferten Produkte können abweichen. Technische Angaben sind Richtwerte und werden im Angebot bestätigt.</p>
<h2>5. Geistiges Eigentum</h2>
<p>Die Inhalte der Website sind geschützt (siehe {a(lg, L["legal"])}). Sie dürfen die Website ansehen und Auszüge ausdrucken, um unsere Produkte für Ihr Unternehmen zu prüfen. Jede andere Nutzung bedarf unserer vorherigen schriftlichen Zustimmung.</p>
<h2>6. Nutzung der Website</h2>
<p>Sie verpflichten sich, den Betrieb oder die Sicherheit der Website nicht zu beeinträchtigen, Inhalte nicht automatisiert in großem Umfang auszulesen und keine irreführenden Anfragen oder Anfragen im Namen Dritter ohne deren Zustimmung zu senden.</p>
<h2>7. Haftung</h2>
<p>Wir achten auf die Richtigkeit der veröffentlichten Informationen, können aber nicht garantieren, dass sie vollständig, fehlerfrei oder aktuell sind. Die Website kann unterbrochen sein, etwa wegen Wartung oder durch den Hoster. Soweit gesetzlich zulässig, haftet {COMPANY} nicht für mittelbare Schäden aus der Nutzung der Website oder der fehlenden Erreichbarkeit. Diese Bedingungen schließen die Haftung für Vorsatz und grobe Fahrlässigkeit, für Schäden aus der Verletzung des Lebens, des Körpers oder der Gesundheit sowie jede sonstige Haftung, die nach geltendem Recht nicht ausgeschlossen oder beschränkt werden kann, weder aus noch beschränken sie diese.</p>
<h2>8. Externe Links</h2>
<p>Die Website enthält Links zu Websites Dritter (zum Beispiel der Website der Gruppe, GitHub oder der CNIL). Wir haben keinen Einfluss auf diese Websites und sind für deren Inhalte und Datenschutzpraktiken nicht verantwortlich.</p>
<h2>9. Datenschutz und Cookies</h2>
<p>Siehe {a(pv, L["privacy"])} und {a(ck, L["cookies"])}.</p>
<h2>10. Änderungen</h2>
<p>Wir können diese Bedingungen jederzeit ändern. Maßgeblich ist die zum Zeitpunkt Ihres Besuchs online abrufbare Fassung; das Datum der letzten Aktualisierung steht oben auf der Seite.</p>
<h2>11. Anwendbares Recht und Gerichtsstand</h2>
<p>Anwendbares Recht und Gerichtsstand: {t}</p>
"""
    if lang == "es":
        return f"""
<h2>1. Objeto</h2>
<p>Estas condiciones regulan el uso del sitio {DOMAIN} (el «Sitio»), publicado por {COMPANY} (véase el {a(lg, L["legal"].lower())}). Al utilizar el Sitio, usted acepta estas condiciones.</p>
<h2>2. Un sitio informativo para profesionales</h2>
<p>El Sitio presenta los productos de la marca AuraBridge a profesionales: distribuidores, mayoristas, centros de estética y cuidado personal y compradores profesionales. No permite la venta en línea ni la creación de cuentas, y no está destinado a la venta a consumidores.</p>
<h2>3. Ausencia de oferta contractual</h2>
<p>La información publicada en el Sitio es meramente orientativa y no constituye una oferta de contrato. Los precios, cantidades mínimas, plazos de entrega, especificaciones, embalajes y condiciones de venta se fijan exclusivamente en un presupuesto escrito y en un contrato entre las partes. La gama y las características de los productos pueden cambiar sin previo aviso.</p>
<h2>4. Información e imágenes de los productos</h2>
<p>Las fotografías e ilustraciones no tienen carácter contractual. El color, el acabado, los accesorios y el embalaje de los productos entregados pueden diferir de los mostrados. Las especificaciones técnicas son orientativas y se confirman en el presupuesto.</p>
<h2>5. Propiedad intelectual</h2>
<p>Los contenidos del Sitio están protegidos (véase el {a(lg, L["legal"].lower())}). Puede consultar el Sitio e imprimir extractos para evaluar nuestros productos en el marco de su actividad. Cualquier otro uso requiere nuestra autorización previa y por escrito.</p>
<h2>6. Uso del Sitio</h2>
<p>Usted se compromete a no perjudicar el funcionamiento ni la seguridad del Sitio, a no extraer su contenido de forma automatizada y masiva, y a no enviar solicitudes engañosas o en nombre de terceros sin su consentimiento.</p>
<h2>7. Responsabilidad</h2>
<p>Procuramos que la información publicada sea exacta, pero no podemos garantizar que sea completa, esté libre de errores o actualizada. El Sitio puede interrumpirse, por ejemplo por mantenimiento o por causas del proveedor de alojamiento. En la medida permitida por la ley, {COMPANY} no será responsable de los daños indirectos derivados del uso del Sitio o de la imposibilidad de acceder a él. Nada en estas condiciones excluye ni limita la responsabilidad por dolo o culpa grave, por daños personales, ni ninguna otra responsabilidad que no pueda excluirse o limitarse conforme a la ley aplicable.</p>
<h2>8. Enlaces externos</h2>
<p>El Sitio contiene enlaces a sitios de terceros (por ejemplo, el sitio del grupo, GitHub o la CNIL). No controlamos esos sitios y no somos responsables de su contenido ni de sus prácticas en materia de datos personales.</p>
<h2>9. Datos personales y cookies</h2>
<p>Consulte la {a(pv, L["privacy"].lower())} y la {a(ck, L["cookies"].lower())}.</p>
<h2>10. Modificación de las condiciones</h2>
<p>Podemos modificar estas condiciones en cualquier momento. La versión aplicable es la publicada en el momento de su visita; la fecha de la última actualización figura al inicio de la página.</p>
<h2>11. Ley aplicable y jurisdicción</h2>
<p>Ley aplicable y tribunales competentes: {t}</p>
"""
    return f"""
<h2>1. 适用范围</h2>
<p>本条款规范网站 {DOMAIN}（“本站”）的使用。本站由 {COMPANY} 发布（见{a(lg, L["legal"])}）。使用本站即表示您接受本条款。</p>
<h2>2. 面向企业客户的信息网站</h2>
<p>本站向企业客户介绍 AuraBridge 品牌产品，包括经销商、批发商、美容与护理机构及专业采购方。本站不提供在线销售和用户账户，也不面向消费者销售。</p>
<h2>3. 不构成要约</h2>
<p>本站发布的信息仅供参考，不构成订立合同的要约。价格、最低起订量、交期、规格、包装和销售条件，仅以双方之间的书面报价和合同为准。产品系列和产品特性可能变更，恕不另行通知。</p>
<h2>4. 产品信息和图片</h2>
<p>照片和插图仅供参考。实际交付产品的颜色、外观、配件和包装可能与展示不同。技术规格为参考值，以报价单确认的为准。</p>
<h2>5. 知识产权</h2>
<p>本站内容受保护（见{a(lg, L["legal"])}）。您可以浏览本站并打印摘录，用于在业务中评估我们的产品。其他任何使用均须事先取得我们的书面许可。</p>
<h2>6. 网站使用规范</h2>
<p>您同意不干扰本站的运行或安全，不以自动化方式大规模抓取本站内容，不发送误导性请求，也不未经他人同意以其名义发送请求。</p>
<h2>7. 责任</h2>
<p>我们尽力确保所发布信息准确，但不保证其完整、无误或及时更新。本站可能因维护或托管方原因而中断。在法律允许的范围内，{COMPANY} 不对因使用或无法访问本站而产生的间接损失承担责任。本条款不排除也不限制对欺诈或重大过失、人身伤害或死亡的责任，以及依适用法律不得排除或限制的任何其他责任。</p>
<h2>8. 外部链接</h2>
<p>本站包含指向第三方网站的链接（例如集团网站、GitHub 或 CNIL）。我们无法控制这些网站，对其内容和个人数据处理做法不承担责任。</p>
<h2>9. 个人数据与 Cookie</h2>
<p>见{a(pv, L["privacy"])}和{a(ck, L["cookies"])}。</p>
<h2>10. 条款变更</h2>
<p>我们可随时修改本条款。适用的版本是您访问时在线发布的版本；最后更新日期显示在页面顶部。</p>
<h2>11. 适用法律和管辖</h2>
<p>适用法律和管辖法院：{t}</p>
"""


BODIES = {"legal": legal_body, "privacy": privacy_body, "cookies": cookies_body, "terms": terms_body}
