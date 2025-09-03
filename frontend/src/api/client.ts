const BASE_URL: string = (process.env.NEXT_PUBLIC_API_BASE_URL as string) ?? 'http://localhost:5062';

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const url = `${BASE_URL}${path}`;
  const method = (options.method || 'GET').toUpperCase();

  const requestHasBody = options.body !== undefined && options.body !== null && method !== 'GET' && method !== 'DELETE';

  const headers: HeadersInit = {
    ...(requestHasBody ? { 'Content-Type': 'application/json' } : {}),
    ...options.headers,
  };

  const res = await fetch(url, {
    ...options,
    method,
    headers,
  });

  const contentType = res.headers.get('content-type') ?? '';
  const responseIsJson = contentType.includes('application/json') || contentType.includes('text/json');

  if (!res.ok) {
    const message = responseIsJson ? (await res.text()) : await res.text();
    throw new Error(`HTTP ${res.status} ${res.statusText}${message ? ` - ${message}` : ''}`);
  }

  if (res.status === 204 || res.status === 205) {
    return undefined as unknown as T;
  }
  if (responseIsJson) {
    const text = await res.text();
    return (text ? JSON.parse(text) : undefined) as T;
  }
  return undefined as unknown as T;
}

export const api = {
  get: <T>(path: string) => request<T>(path, { method: 'GET' }),
  post: <T, B>(path: string, body: B) => request<T>(path, { method: 'POST', body: JSON.stringify(body) }),
  put: <T, B>(path: string, body: B) => request<T>(path, { method: 'PUT', body: JSON.stringify(body) }),
  patch: <T, B>(path: string, ops: B) => request<T>(path, { method: 'PATCH', body: JSON.stringify(ops), headers: { 'Content-Type': 'application/json-patch+json' } }),
  delete: <T>(path: string) => request<T>(path, { method: 'DELETE' })
};


