export async function getUserFromToken() {
  const token = localStorage.getItem("token");

  if (!token) return null;

  try {
    const response = await fetch("http://localhost:5000/auth/me", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    if (!response.ok) {
      return null;
    }

    const data = await response.json();

    return data.user;
  } catch (error) {
    return null;
  }
}
