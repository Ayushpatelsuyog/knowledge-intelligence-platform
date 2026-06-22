// FILE: frontend/next.config.js
// PURPOSE: Next.js configuration for standalone output, API proxy rewrites, and image optimization settings.
//
// PRD SECTION: 14.1 Local Development, 14. Deployment Architecture, 12.1 Project Structure
//
// WHAT TO BUILD:
//   - Configure Next.js for standalone output (output: "standalone") for Docker/container compatibility.
//   - Set up async rewrites so /api/:path* proxies to the FastAPI backend (default http://localhost:8000).
//   - Disable image optimization (unoptimized: true) for environments without Next.js image optimization service.
//   - Add environment variable fallbacks for NEXT_PUBLIC_API_URL.
//   - Optional: add headers for CORS, security headers, or cache-control in future phases.
//
// KEY REQUIREMENTS:
//   - Rewrites must use environment variable NEXT_PUBLIC_API_URL with localhost:8000 fallback.
//   - Standalone output supports containerized deployment without extra dependencies.
//   - Must be SSR-safe; no browser-only globals in top-level config.
//   - Compatible with Next.js 14 App Router.
//
// TYPES / INTERFACES:
//   - NextConfig (from next)
//
// DEPENDENCIES:
//   - next
//
// ACCEPTANCE CRITERIA:
//   [ ] /api/* routes proxy to the backend API server.
//   [ ] Standalone output enabled for container builds.
//   [ ] Images are unoptimized (local dev compatible).
//   [ ] Config loads without errors in development and production.
//   [ ] NEXT_PUBLIC_API_URL env var is respected.
//
// TODO: Replace all stub code below with full working implementation.

/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "standalone",
  async rewrites() {
    return [
      {
        source: "/api/:path*",
        destination: `${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"}/api/:path*`,
      },
    ];
  },
  images: {
    unoptimized: true,
  },
};

module.exports = nextConfig;
