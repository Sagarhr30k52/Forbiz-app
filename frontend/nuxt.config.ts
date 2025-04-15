// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: "2024-11-01",
  devtools: { enabled: true },
  modules: ["@pinia/nuxt", "nuxt-quasar-ui", "@nuxt/eslint"],
  plugins: [
    // "@/plugins/fetch.js",
  ],
  css: ["@/assets/style/custom-styles.css"],

  runtimeConfig: {
    public: {
      NUXT_API_URL: process.env.NUXT_PUBLIC_API_URL,
    },
  },

  quasar: {
    cssAddon: true,
    // brand: {
    //   primary: "#f5f5f5",
    //   primary2: "#fafafa",
    //   secondary: "#1d1d1d",
    //   secondary2: "#212121",
    // },
    config: {
      brand: {
        primary: "#f5f5f5",
        primary2: "#fafafa",
        secondary: "#1d1d1d",
        secondary2: "#212121",
      },
    },
    sassVariables: true,
    plugins: ["AppFullscreen", "Dialog", "Loading", "LoadingBar", "Notify"],
    extras: {
      fontIcons: [
        "material-symbols-outlined",
        "material-symbols-rounded",
        "material-symbols-sharp",
      ],
      animations: "all",
    },
  },
});
