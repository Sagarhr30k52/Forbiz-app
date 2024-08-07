import { useLandingApi } from '~/api/interceptor';

const { apiCall } = useLandingApi();

export const ProductData = async (endpoint: string) => {
  try {
    const response = await apiCall(endpoint, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    return response;
  } catch (error) {
    console.error("Failed to fetch data", error);
    throw error;
  }
};
