// frontend/src/app/auth/signup/page.tsx
'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import RegistrationForm from '../../../components/RegistrationForm';
import { RegisterRequest, AuthResponse } from '../../../lib/types';
import { apiClient } from '../../../lib/api';

const SignupPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();

  const handleRegister = async (userData: RegisterRequest) => {
    setLoading(true);
    setError(null);

    try {
      // Register the user with the backend
      const response: AuthResponse = await apiClient.register(userData.email, userData.password);

      // Store the token and user info in localStorage
      localStorage.setItem('token', response.access_token);
      localStorage.setItem('user_id', response.user_id);
      localStorage.setItem('email', response.email);

      // Redirect to the dashboard
      router.push('/dashboard');
      router.refresh(); // Refresh to update the auth state
    } catch (err) {
      setError('Registration failed. Please try again.');
      console.error('Registration error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <RegistrationForm onRegister={handleRegister} loading={loading} error={error || undefined} />
  );
};

export default SignupPage;