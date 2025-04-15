// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  devtools: { enabled: true },
  modules: ["@pinia/nuxt", "nuxt-quasar-ui", "@vee-validate/nuxt"],

  veeValidate: {
    // disable or enable auto imports
    autoImports: true,
    // Use different names for components
    componentNames: {
      Form: "VeeForm",
      Field: "VeeField",
      FieldArray: "VeeFieldArray",
      ErrorMessage: "VeeErrorMessage",
    },
  },

  runtimeConfig: {
    public: {
      NUXT_API_URL: process.env.NUXT_PUBLIC_API_URL,
    },
  },

  quasar: {
    cssAddon: true,
    plugins: ["AppFullscreen", "Dialog", "Loading", "LoadingBar", "Notify"],
    extras: {
      fontIcons: [
        "material-symbols-outlined",
        "material-symbols-rounded",
        "material-symbols-sharp",
      ],
      animations: "all",
    },
    sassVariables: true,
    config: {
      brand: {
        primary: "#0062e3",
      },
    },
  },

  css: ["@/assets/style/custom-styles.css"],

  app: {
    head: {
      script: [
        {
          src: "https://platform.twitter.com/widgets.js",
          async: true,
          charset: "utf-8",
        },
      ],
    },
  },

  compatibilityDate: "2025-04-01",
});