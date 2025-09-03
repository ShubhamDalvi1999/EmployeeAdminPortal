import '../styles.css';

export const metadata = {
  title: 'Employee Admin Portal',
  description: 'Manage employees',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        {children}
      </body>
    </html>
  );
}


