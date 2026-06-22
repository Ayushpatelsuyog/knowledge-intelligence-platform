"use client";

import { useEffect, useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { useJobs } from "@/hooks/useJobs";
import { api } from "@/lib/api";
import type { Project, KnowledgeBase, Document } from "@/types";

export default function DashboardPage() {
  const { jobs, isLoading: jobsLoading, fetchJobs } = useJobs();
  const [projects, setProjects] = useState<Project[]>([]);
  const [kbs, setKbs] = useState<KnowledgeBase[]>([]);
  const [docs, setDocs] = useState<Document[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function load() {
      setLoading(true);
      try {
        const [pRes, kRes, dRes] = await Promise.all([
          api.get<Project[]>("/projects"),
          api.get<KnowledgeBase[]>("/knowledge-bases"),
          api.get<Document[]>("/documents"),
        ]);
        setProjects(pRes.data);
        setKbs(kRes.data);
        setDocs(dRes.data);
      } catch { }
      setLoading(false);
    }
    load();
    fetchJobs();
  }, [fetchJobs]);

  const stats = [
    { title: "Total Projects", value: projects.length, change: `${projects.filter((_, i) => i > projects.length - 3).length} active` },
    { title: "Knowledge Bases", value: kbs.length, change: `${kbs.filter((k) => k.status === "active").length} active` },
    { title: "Documents", value: docs.length, change: `${docs.filter((d) => d.status === "approved").length} approved` },
    { title: "Jobs Completed", value: jobs.filter((j) => j.status === "completed").length, change: `${jobs.filter((j) => j.status === "running").length} running` },
  ];

  const recentJobs = jobs.slice(0, 5);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Dashboard</h1>
        <p className="text-muted-foreground">Overview of your workspace.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {loading ? Array.from({ length: 4 }).map((_, i) => (
          <Card key={i}><CardHeader><Skeleton className="h-4 w-24" /></CardHeader><CardContent><Skeleton className="h-8 w-16" /></CardContent></Card>
        )) : stats.map((stat) => (
          <Card key={stat.title}>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">{stat.title}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stat.value}</div>
              <p className="text-xs text-muted-foreground">{stat.change}</p>
            </CardContent>
          </Card>
        ))}
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        <Card className="col-span-2">
          <CardHeader>
            <CardTitle>Recent Jobs</CardTitle>
            <CardDescription>Latest extraction and processing jobs.</CardDescription>
          </CardHeader>
          <CardContent>
            {jobsLoading ? (
              <div className="space-y-2">
                {[1, 2, 3].map((i) => (
                  <div key={i} className="flex items-center justify-between rounded-md border p-3">
                    <Skeleton className="h-4 w-32" />
                    <Skeleton className="h-5 w-20" />
                  </div>
                ))}
              </div>
            ) : recentJobs.length === 0 ? (
              <p className="text-sm text-muted-foreground py-4 text-center">No jobs yet. Create one to get started.</p>
            ) : (
              <div className="space-y-2">
                {recentJobs.map((job) => (
                  <div key={job.id} className="flex items-center justify-between rounded-md border p-3">
                    <div>
                      <p className="text-sm font-medium">{job.name}</p>
                      <p className="text-xs text-muted-foreground">{new Date(job.createdAt).toLocaleDateString()}</p>
                    </div>
                    <Badge variant={job.status === "completed" ? "default" : job.status === "running" ? "secondary" : "outline"}>
                      {job.status}
                    </Badge>
                  </div>
                ))}
              </div>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Activity</CardTitle>
            <CardDescription>Job status overview.</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {["completed", "running", "pending", "failed"].map((status) => {
                const count = jobs.filter((j) => j.status === status).length;
                return (
                  <div key={status} className="flex items-center justify-between">
                    <span className="text-sm capitalize">{status}</span>
                    <Badge variant={status === "completed" ? "default" : status === "running" ? "secondary" : "outline"}>
                      {count}
                    </Badge>
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
