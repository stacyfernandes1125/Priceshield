import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000";

export const searchProducts = async (query) => {
  const response = await axios.get(`${API_BASE_URL}/search`, {
    params: { query },
  });

  return response.data;
};
