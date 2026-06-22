/*
  FILE: frontend/src/app/api/route.ts
  PURPOSE: Next.js App Router API route placeholder. Optional proxy route for backend API calls if needed.
  PRD SECTION: 12.1 (Project Structure - app/api/)

  WHAT TO BUILD:
    - Optional Next.js API route that can proxy requests to the backend if needed.
    - For now this is a simple health-check endpoint or pass-through proxy.
    - Most API calls will go directly from frontend to backend via axios in lib/api.ts.

  KEY REQUIREMENTS:
    - This route is OPTIONAL. The primary API client is lib/api.ts which talks directly to the FastAPI backend.
    - Can be used for server-side operations that need to hide API keys or perform SSR data fetching.
    - If implemented, should forward requests to NEXT_PUBLIC_API_URL with proper headers.

  ACCEPTANCE CRITERIA:
    [ ] GET /api returns a health status or passes through to backend health endpoint.
    [ ] If proxying, preserves auth headers and tenant context.
    [ ] Handles CORS properly if called from external sources.
    [ ] Does not break the frontend if left as a simple placeholder.

  TODO: Replace stub with actual proxy logic if server-side API routing is needed.
*/

import { NextResponse } from "next/server";

export async function GET() {
  return NextResponse.json({ status: "ok", service: "frontend-api-proxy" });
}
