// frontend/src/app/auth/signin/page.tsx
'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import LoginForm from '../../../components/LoginForm';
import { LoginRequest, AuthResponse } from '../../../lib/types';
import { apiClient } from '../../../lib/api';

const SigninPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();

  const handleLogin = async (userData: LoginRequest) => {
    setLoading(true);
    setError(null);

    try {
      // Login the user with the backend
      const response: AuthResponse = await apiClient.login(userData.email, userData.password);

      // Store the token and user info in localStorage
      localStorage.setItem('token', response.access_token);
      localStorage.setItem('user_id', response.user_id);
      localStorage.setItem('email', response.email);

      // Redirect to the dashboard
      router.push('/dashboard');
      router.refresh(); // Refresh to update the auth state
    } catch (err) {
      setError('Login failed. Please check your credentials and try again.');
      console.error('Login error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <LoginForm onLogin={handleLogin} loading={loading} error={error || undefined} />
  );
};

export default SigninPage;