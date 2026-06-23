const BASE_URL = 'http://localhost:8000';

const handle401 = () => {
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  window.location.href = '/#/login';
};

const authFetch = async (url, options = {}) => {
  const token = localStorage.getItem('token');
  const headers = { 'Content-Type': 'application/json', ...options.headers };
  if (token) {
    headers['Authorization'] = `Token ${token}`;
  }
  const res = await fetch(url, { ...options, headers });
  if (res.status === 401) {
    handle401();
    throw new Error(await res.text());
  }
  return res;
};

const apiCall = async (url, options = {}) => {
  const res = await authFetch(url, options);
  if (!res.ok) throw new Error(await res.text());
  return res.json();
};

const apiCallRaw = async (url, options = {}) => {
  const res = await authFetch(url, options);
  if (!res.ok) throw new Error(await res.text());
  return true;
};

export const api = {
  // Auth APIs
  login: async (username, password) => {
    const res = await fetch(`${BASE_URL}/api/auth/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password }),
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },

  register: async (userData) => {
    const res = await fetch(`${BASE_URL}/api/auth/register/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },

  // Users APIs
  getUsers: (role = '') => apiCall(`${BASE_URL}/api/users/?role=${role}`),

  createUser: (userData) => apiCall(`${BASE_URL}/api/users/`, {
    method: 'POST', body: JSON.stringify(userData),
  }),

  updateUser: (id, userData) => apiCall(`${BASE_URL}/api/users/${id}/`, {
    method: 'PATCH', body: JSON.stringify(userData),
  }),

  // Salons APIs
  getSalons: (managerId = '') => {
    const url = managerId ? `${BASE_URL}/api/salons/?manager=${managerId}` : `${BASE_URL}/api/salons/`;
    return apiCall(url);
  },

  getSalonsByHairdresser: (hairdresserId) => apiCall(`${BASE_URL}/api/salons/?hairdresser=${hairdresserId}`),

  getSalon: (id) => apiCall(`${BASE_URL}/api/salons/${id}/`),

  createSalon: (salonData) => apiCall(`${BASE_URL}/api/salons/`, {
    method: 'POST', body: JSON.stringify(salonData),
  }),

  updateSalon: (id, salonData) => apiCall(`${BASE_URL}/api/salons/${id}/`, {
    method: 'PATCH', body: JSON.stringify(salonData),
  }),

  // Services APIs
  getServices: (salonId = '') => apiCall(`${BASE_URL}/api/services/?salon=${salonId}`),

  createService: (serviceData) => apiCall(`${BASE_URL}/api/services/`, {
    method: 'POST', body: JSON.stringify(serviceData),
  }),

  updateService: (id, serviceData) => apiCall(`${BASE_URL}/api/services/${id}/`, {
    method: 'PATCH', body: JSON.stringify(serviceData),
  }),

  deleteService: (id) => apiCallRaw(`${BASE_URL}/api/services/${id}/`, {
    method: 'DELETE',
  }),

  // Salon Publications
  getSalonPublications: (salonId = '') => apiCall(`${BASE_URL}/api/salon-publications/?salon=${salonId}`),

  createSalonPublication: (pubData) => apiCall(`${BASE_URL}/api/salon-publications/`, {
    method: 'POST', body: JSON.stringify(pubData),
  }),

  deleteSalonPublication: (id) => apiCallRaw(`${BASE_URL}/api/salon-publications/${id}/`, {
    method: 'DELETE',
  }),

  // Users by role
  getUsersByRole: (role) => apiCall(`${BASE_URL}/api/users/?role=${role}`),

  // Salon management
  addHairdresser: (salonId, hairdresserId) => apiCall(`${BASE_URL}/api/salons/${salonId}/add_hairdresser/`, {
    method: 'POST', body: JSON.stringify({ hairdresser_id: hairdresserId }),
  }),

  removeHairdresser: (salonId, hairdresserId) => apiCall(`${BASE_URL}/api/salons/${salonId}/remove_hairdresser/`, {
    method: 'POST', body: JSON.stringify({ hairdresser_id: hairdresserId }),
  }),

  // Hairstyle Publications
  getHairstyles: (hairdresserId = '') => apiCall(`${BASE_URL}/api/hairstyle-publications/?hairdresser=${hairdresserId}`),

  getAllHairstylePublications: () => apiCall(`${BASE_URL}/api/hairstyle-publications/`),

  createHairstyle: (hairstyleData) => apiCall(`${BASE_URL}/api/hairstyle-publications/`, {
    method: 'POST', body: JSON.stringify(hairstyleData),
  }),

  updateHairstyle: (id, hairstyleData) => apiCall(`${BASE_URL}/api/hairstyle-publications/${id}/`, {
    method: 'PATCH', body: JSON.stringify(hairstyleData),
  }),

  deleteHairstyle: (id) => apiCallRaw(`${BASE_URL}/api/hairstyle-publications/${id}/`, {
    method: 'DELETE',
  }),

  // Reviews
  createReview: (reviewData) => apiCall(`${BASE_URL}/api/reviews/`, {
    method: 'POST', body: JSON.stringify(reviewData),
  }),

  // Availabilities (Schedule)
  getAvailabilities: (hairdresserId = '') => apiCall(`${BASE_URL}/api/availability/?hairdresser=${hairdresserId}`),

  createAvailability: (availabilityData) => apiCall(`${BASE_URL}/api/availability/`, {
    method: 'POST', body: JSON.stringify(availabilityData),
  }),

  deleteAvailability: (id) => apiCallRaw(`${BASE_URL}/api/availability/${id}/`, {
    method: 'DELETE',
  }),

  // Appointments (Bookings)
  getAppointments: () => apiCall(`${BASE_URL}/api/appointments/`),

  createAppointment: (apptData) => apiCall(`${BASE_URL}/api/appointments/`, {
    method: 'POST', body: JSON.stringify(apptData),
  }),

  updateAppointment: (id, apptData) => apiCall(`${BASE_URL}/api/appointments/${id}/`, {
    method: 'PATCH', body: JSON.stringify(apptData),
  }),

  // Chats
  getChats: () => apiCall(`${BASE_URL}/api/chats/`),

  createChat: (chatData) => apiCall(`${BASE_URL}/api/chats/`, {
    method: 'POST', body: JSON.stringify(chatData),
  }),

  findOrCreateChat: (chatData) => apiCall(`${BASE_URL}/api/chats/find_or_create/`, {
    method: 'POST', body: JSON.stringify(chatData),
  }),

  getChatMessages: (chatId) => apiCall(`${BASE_URL}/api/chats/${chatId}/messages/`),

  sendMessage: (chatId, content) => apiCall(`${BASE_URL}/api/chats/${chatId}/send_message/`, {
    method: 'POST', body: JSON.stringify({ content }),
  }),
};
