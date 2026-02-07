// frontend/src/components/ProtectedRoute.tsx
'use client';

import { useRouter } from 'next/navigation';
import { useEffect, ReactNode } from 'react';

interface ProtectedRouteProps {
  children: ReactNode;
  fallbackRoute?: string;
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallbackRoute = '/auth/signin'
}) => {
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      router.push(fallbackRoute);
    }
  }, [router, fallbackRoute]);

  // Check if user has a token
  const token = localStorage.getItem('token');
  if (!token) {
    // Don't render anything while redirecting
    return null;
  }

  return <>{children}</>;
};

export default ProtectedRoute;