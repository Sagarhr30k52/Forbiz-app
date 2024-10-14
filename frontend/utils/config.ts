export const useBaseURL = () => {
  const config = useRuntimeConfig();
  return config.public.NUXT_API_URL;
};

export const useSpecificURL = (appName: string) => {
  return `${useBaseURL()}${appName}/`;
}