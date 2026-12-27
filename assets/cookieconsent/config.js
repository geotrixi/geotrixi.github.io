// Einwilligungsbanner (CookieConsent 3.3.1, https://github.com/orestbida/cookieconsent)
CookieConsent.run({
  categories: {
    necessary: { enabled: true, readOnly: true },
    analytics: {
      autoClear: {
        cookies: [
          { name: /^_ga/ },
          { name: /^_ga/, domain: 'geo.kmzl.de' },
          { name: /^_ga/, domain: 'kmzl.de' }
        ],
        reloadPage: true
      }
    }
  },
  guiOptions: {
    consentModal: { layout: 'box', position: 'bottom left', equalWeightButtons: true },
    preferencesModal: { layout: 'box', equalWeightButtons: true }
  },
  language: {
    default: 'de',
    translations: {
      de: {
        consentModal: {
          title: 'Darf ich Besuche zählen?',
          description: 'Mit Ihrer Einwilligung nutzt diese Website Google Analytics, um zu verstehen, welche Seiten gelesen werden. Dabei werden Cookies gesetzt und Daten an Google übertragen, auch in die USA. Sie können Ihre Einwilligung jederzeit widerrufen.',
          acceptAllBtn: 'Akzeptieren',
          acceptNecessaryBtn: 'Ablehnen',
          showPreferencesBtn: 'Einstellungen',
          footer: '<a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a>'
        },
        preferencesModal: {
          title: 'Datenschutz-Einstellungen',
          acceptAllBtn: 'Alle akzeptieren',
          acceptNecessaryBtn: 'Alle ablehnen',
          savePreferencesBtn: 'Auswahl speichern',
          closeIconLabel: 'Schließen',
          sections: [
            {
              title: 'Notwendig',
              description: 'Speichert nur Ihre Auswahl in diesem Fenster.',
              linkedCategory: 'necessary'
            },
            {
              title: 'Statistik (Google Analytics)',
              description: 'Zählt Besuche und zeigt, welche Seiten gelesen werden. Wird erst nach Ihrer Einwilligung geladen.',
              linkedCategory: 'analytics'
            }
          ]
        }
      }
    }
  }
});
