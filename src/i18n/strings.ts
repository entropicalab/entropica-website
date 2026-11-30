// translation strings for nav chrome, footer, recurring labels.
// page-body copy lives in the page files themselves (mirrored under /es).
// keep keys flat, easier to grep and audit.

export type Locale = 'en' | 'es';

export const locales: Locale[] = ['es', 'en'];
export const defaultLocale: Locale = 'es';

export const t = {
  en: {
    // nav
    'nav.modeling': 'modeling support',
    'nav.work': 'work',
    'nav.manufacturers': 'manufacturers',
    'nav.services': 'services',
    'nav.about': 'about',
    'nav.journal': 'resources',
    'nav.faq': 'faq',
    'nav.contact': 'contact',

    // blog info band
    'blog.intro': 'intro',
    'blog.categories': 'categories',
    'blog.tags': 'tags',
    'blog.keywords': 'keywords',
    'blog.published': 'published',

    // chrome / actions
    'cta.contact': 'reach out',
    'cta.viewWork': 'see the work',
    'cta.viewProject': 'view project',
    'cta.readMore': 'read more',
    'cta.back': '← back',

    // footer
    'footer.tagline': 'building-performance modeling.',
    'footer.bio': 'entrópica is a building-performance modeling practice in panamá. energy, daylight, comfort and airflow simulations for consultancies and design teams.',
    'footer.studio': 'entrópica',
    'footer.work': 'work',
    'footer.contact': 'contact',
    'footer.address': 'ph plaza mar · paitilla · panamá',
    'footer.legal': 'watts & matter consulting, s. e.p. · est. 2020',
    'footer.copyright': '© entrópica · all rights reserved',

    // case study labels
    'meta.location': 'location',
    'meta.year': 'year',
    'meta.area': 'area',
    'meta.typology': 'typology',
    'meta.status': 'status',
    'meta.role': 'role',
    'meta.client': 'client',

    // typologies
    'typology.residential': 'residential',
    'typology.commercial': 'commercial',
    'typology.institutional': 'institutional',
    'typology.mixedUse': 'mixed-use',

    // form
    'form.name': 'name',
    'form.email': 'email',
    'form.company': 'company (optional)',
    'form.location': 'project location',
    'form.typology': 'project type',
    'form.brief': 'tell us about the project',
    'form.send': 'send',
    'form.typology.placeholder': 'select one',
    'form.sent.title': 'message received.',
    'form.sent.body': "we'll reply within one working day.",
    'form.error': "that didn't go through. try again, or write to us at",

    // consent banner
    'consent.eyebrow': '// privacy',
    'consent.text': 'this site uses google analytics to measure how it is used. cookies are only stored if you accept. if you decline, google only receives a cookieless visit count.',
    'consent.accept': 'accept',
    'consent.decline': 'decline',
    'consent.more': 'more info',

    // privacy page
    'privacy.title': 'privacy notice.',
    'privacy.lede': "what we collect, why, and how to turn it off.",
  },
  es: {
    // nav
    'nav.modeling': 'modeling support',
    'nav.work': 'proyectos',
    'nav.manufacturers': 'manufacturers',
    'nav.services': 'servicios',
    'nav.about': 'nosotros',
    'nav.journal': 'recursos',
    'nav.faq': 'faq',
    'nav.contact': 'contacto',

    // blog info band
    'blog.intro': 'intro',
    'blog.categories': 'categorías',
    'blog.tags': 'etiquetas',
    'blog.keywords': 'palabras clave',
    'blog.published': 'publicado',

    // chrome / actions
    'cta.contact': 'escríbenos',
    'cta.viewWork': 'ver proyectos',
    'cta.viewProject': 'ver proyecto',
    'cta.readMore': 'leer más',
    'cta.back': '← atrás',

    // footer
    'footer.tagline': 'edificios frescos en lugares calurosos.',
    'footer.bio': 'entrópica es un estudio de arquitectura tropical en panamá enfocado en la energía. usamos ciencia climática y física de la edificación para diseñar edificios frescos en lugares cálidos.',
    'footer.studio': 'estudio',
    'footer.work': 'proyectos',
    'footer.contact': 'contacto',
    'footer.address': 'ph plaza mar · paitilla · panamá',
    'footer.legal': 'watts & matter consulting, s. e.p. · fundada en 2020',
    'footer.copyright': '© entrópica · todos los derechos reservados',

    // case study labels
    'meta.location': 'ubicación',
    'meta.year': 'año',
    'meta.area': 'área',
    'meta.typology': 'tipología',
    'meta.status': 'estado',
    'meta.role': 'rol',
    'meta.client': 'cliente',

    // typologies
    'typology.residential': 'residencial',
    'typology.commercial': 'comercial',
    'typology.institutional': 'institucional',
    'typology.mixedUse': 'uso mixto',

    // form
    'form.name': 'nombre',
    'form.email': 'correo',
    'form.company': 'empresa (opcional)',
    'form.location': 'ubicación del proyecto',
    'form.typology': 'tipo de proyecto',
    'form.brief': 'cuéntanos sobre el proyecto',
    'form.send': 'enviar',
    'form.typology.placeholder': 'selecciona una opción',
    'form.sent.title': 'mensaje recibido.',
    'form.sent.body': 'te respondemos en un día hábil.',
    'form.error': 'no se pudo enviar. intenta de nuevo o escríbenos a',

    // consent banner
    'consent.eyebrow': '// privacidad',
    'consent.text': 'este sitio usa google analytics para medir su uso. solo se guardan cookies si aceptas. si rechazas, google solo recibe un conteo de la visita, sin cookies.',
    'consent.accept': 'aceptar',
    'consent.decline': 'rechazar',
    'consent.more': 'más información',

    // privacy page
    'privacy.title': 'aviso de privacidad.',
    'privacy.lede': 'qué recolectamos, por qué, y cómo desactivarlo.',
  },
} as const;

export type TranslationKey = keyof typeof t.en;

export function translate(locale: Locale, key: TranslationKey): string {
  return t[locale][key] ?? t.en[key] ?? key;
}
