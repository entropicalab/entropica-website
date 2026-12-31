// structured data (schema.org ProfessionalService) for /en/ and
// /en/modeling-support/. rev 2, part B5. true facts only: nothing about
// saint-gobain or any client under a permission hold.
// legal name spelled exactly as jose gave it (2026-11-23).

// josé's own profile (about page, founder) and the company page (footer,
// contact, the organization's sameAs). jose, 2026-11-24.
export const LINKEDIN = 'https://www.linkedin.com/in/jose-barria-7572a4234';
export const LINKEDIN_COMPANY = 'https://www.linkedin.com/company/entropica-lab/';

export function business(url: string) {
  return {
    '@context': 'https://schema.org',
    '@type': 'ProfessionalService',
    name: 'entrópica',
    legalName: 'Watts And Matter Consulting, S.EP.',
    description:
      'energy, daylight, thermal comfort, facade and airflow simulation studies for consultancies, architecture firms and building-product manufacturers. built and checked by a person.',
    url,
    email: 'info@entropica-lab.com',
    telephone: '+507 6200-6909',
    address: {
      '@type': 'PostalAddress',
      streetAddress: 'PH Plaza Mar, Paitilla',
      addressLocality: 'Panama City',
      addressCountry: 'PA',
    },
    areaServed: [
      { '@type': 'Country', name: 'United States' },
      { '@type': 'Country', name: 'Canada' },
      { '@type': 'Place', name: 'Latin America' },
    ],
    knowsAbout: [
      'building energy modeling',
      'daylight analysis',
      'thermal comfort',
      'CFD',
      'EnergyPlus',
      'Radiance',
      'Ladybug Tools',
    ],
    knowsLanguage: ['en', 'es'],
    founder: {
      '@type': 'Person',
      name: 'José Barría',
      jobTitle: 'founder, lead modeler',
      sameAs: [LINKEDIN],
    },
    sameAs: [LINKEDIN_COMPANY],
  };
}

// the price line as a sentence (jose, 2026-12-30: no longer word for word).
// components/PriceLine.astro renders it with USD in capitals.
export const PRICE_LINE = 'from USD 1,000 a study. you get a fixed quote within one business day, and the study usually takes about 5 business days.';
