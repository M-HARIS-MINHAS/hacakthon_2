// frontend/src/context/AuthContext.tsx
import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';

interface AuthContextType {
  user: any | null; // In a real app, you'd have a proper User type
  login: (userData: any) => void;
  logout: () => void;
  register: (userData: any) => void;
  loading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is logged in on initial load
    const token = localStorage.getItem('token');
    if (token) {
      // In a real app, you might decode the token to get user info
      // For now, we'll just set a placeholder user object
      try {
        // If we have a valid token format, set a basic user state
        setUser({ id: 'current_user', token });
      } catch (error) {
        console.error('Error decoding token:', error);
        localStorage.removeItem('token');
      }
    }
    setLoading(false);
  }, []);

  const login = (userData: any) => {
    // Store the token in localStorage
    localStorage.setItem('token', userData.access_token);
    setUser({ id: userData.user_id, token: userData.access_token });
  };

  const register = (userData: any) => {
    // Registration is similar to login - store the token
    localStorage.setItem('token', userData.access_token);
    setUser({ id: userData.user_id, token: userData.access_token });
  };

  const logout = () => {
    // Remove token and reset user state
    localStorage.removeItem('token');
    setUser(null);
  };

  const value: AuthContextType = {
    user,
    login,
    logout,
    register,
    loading,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};