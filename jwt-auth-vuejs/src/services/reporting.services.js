import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000/';

class ReportService {
  FetchAllGoodies() {
    return axios.get(API_URL + 'api/googies/', { headers: { 'Content-Type': 'application/json', } });
  }
   
  FetchFavoriteGoodies() {
    return axios.get(API_URL + 'api/user-googies/', { headers: { 'Content-Type': 'application/json', } });
  }
}

export default new ReportService