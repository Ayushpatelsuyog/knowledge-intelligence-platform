"use client";

import { useParams } from "next/navigation";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { useJobs } from "@/hooks/useJobs";
import { useEffect } from "react";
import Link from "next/link";

const statusVariant = (status: string) => {
  switch (status) {
    case "completed": return "default";
    case "running": case "queued": return "secondary";
    case "failed": return "destructive";
    default: return "outline";
  }
};

export default function JobDetailPage() {
  const params = useParams();
  const jobId = params.id as string;
  const { currentJob, progress, fetchJobById, subscribeToProgress, isLoading } = useJobs();

  useEffect(() => {
    fetchJobById(jobId);
  }, [jobId, fetchJobById]);

  if (isLoading && !currentJob) {
    return (
      <div className="space-y-6">
        <Skeleton className="h-8 w-64" />
        <div className="grid gap-4 md:grid-cols-3">
          {[1, 2, 3].map((i) => <Skeleton key={i} className="h-24" />)}
        </div>
        <Skeleton className="h-32" />
      </div>
    );
  }

  const job = currentJob;

  if (!job) {
    return (
      <div className="space-y-6">
        <h1 className="text-3xl font-bold tracking-tight">Job Not Found</h1>
        <p className="text-muted-foreground">The job with ID {jobId} was not found.</p>
        <Button asChild><Link href="/jobs">Back to Jobs</Link></Button>
      </div>
    );
  }

  const p = progress || job.progress;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">{job.name}</h1>
          <p className="text-muted-foreground">Job ID: {job.id} &middot; Type: {job.type}</p>
        </div>
        <div className="space-x-2">
          {job.status === "running" && <Button variant="outline">Cancel Job</Button>}
          {(job.status === "completed" || job.status === "awaiting_review") && (
            <Button asChild><Link href={`/jobs/${jobId}/review`}>Review Results</Link></Button>
          )}
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader><CardTitle>Status</CardTitle></CardHeader>
          <CardContent><Badge variant={statusVariant(job.status)}>{job.status}</Badge></CardContent>
        </Card>
        <Card>
          <CardHeader><CardTitle>Progress</CardTitle></CardHeader>
          <CardContent><div className="text-2xl font-bold">{p?.percentage ?? 0}%</div></CardContent>
        </Card>
        <Card>
          <CardHeader><CardTitle>Created</CardTitle></CardHeader>
          <CardContent><div className="text-sm">{new Date(job.createdAt).toLocaleString()}</div></CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Progress Log</CardTitle>
          <CardDescription>Live job progress updates.</CardDescription>
        </CardHeader>
        <CardContent>
          {p ? (
            <div className="rounded-md border p-3">
              <div className="flex items-center justify-between">
                <span className="font-medium">{p.stage}</span>
                <span className="text-sm text-muted-foreground">{p.current} / {p.total}</span>
              </div>
              <div className="mt-2 h-2 w-full rounded-full bg-muted">
                <div className="h-2 rounded-full bg-primary transition-all" style={{ width: `${p.percentage}%` }} />
              </div>
            </div>
          ) : (
            <p className="text-sm text-muted-foreground">No progress data available.</p>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader><CardTitle>Configuration</CardTitle></CardHeader>
        <CardContent>
          <pre className="text-xs bg-muted p-3 rounded-md overflow-auto max-h-48">
            {JSON.stringify(job.configuration, null, 2)}
          </pre>
        </CardContent>
      </Card>
    </div>
  );
}
