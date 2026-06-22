"use client";

import { useEffect, useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Dialog, DialogContent, DialogDescription, DialogFooter,
  DialogHeader, DialogTitle, DialogTrigger,
} from "@/components/ui/dialog";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { JobRunner } from "@/components/data/JobRunner";
import { useJobs } from "@/hooks/useJobs";
import Link from "next/link";
import { Plus, Eye, XCircle } from "lucide-react";

const statusVariant = (status: string) => {
  switch (status) {
    case "completed": return "default";
    case "running": case "queued": return "secondary";
    case "failed": return "destructive";
    default: return "outline";
  }
};

export default function JobsPage() {
  const [isOpen, setIsOpen] = useState(false);
  const { jobs, isLoading, fetchJobs, cancelJob } = useJobs();

  useEffect(() => { fetchJobs(); }, [fetchJobs]);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Jobs</h1>
          <p className="text-muted-foreground">Submit and monitor extraction jobs.</p>
        </div>
        <Dialog open={isOpen} onOpenChange={setIsOpen}>
          <DialogTrigger asChild><Button><Plus className="mr-2 h-4 w-4" />Submit Job</Button></DialogTrigger>
          <DialogContent className="max-w-2xl">
            <DialogHeader>
              <DialogTitle>Submit New Job</DialogTitle>
              <DialogDescription>Configure and start a new extraction job.</DialogDescription>
            </DialogHeader>
            <JobRunner onSubmit={() => { setIsOpen(false); fetchJobs(); }} />
            <DialogFooter>
              <Button onClick={() => setIsOpen(false)} variant="ghost">Cancel</Button>
            </DialogFooter>
          </DialogContent>
        </Dialog>
      </div>

      <Card>
        <CardHeader><CardTitle>All Jobs</CardTitle><CardDescription>{jobs.length} jobs total.</CardDescription></CardHeader>
        <CardContent className="p-0">
          {isLoading ? (
            <div className="p-4 space-y-3">{[1, 2, 3].map((i) => <Skeleton key={i} className="h-10 w-full" />)}</div>
          ) : jobs.length === 0 ? (
            <p className="text-sm text-muted-foreground p-6 text-center">No jobs yet.</p>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Name</TableHead>
                  <TableHead>Type</TableHead>
                  <TableHead>Status</TableHead>
                  <TableHead>Created</TableHead>
                  <TableHead className="w-[120px]">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {jobs.map((job) => (
                  <TableRow key={job.id}>
                    <TableCell className="font-medium">
                      <Link href={`/jobs/${job.id}`} className="hover:underline">{job.name}</Link>
                    </TableCell>
                    <TableCell className="capitalize">{job.type}</TableCell>
                    <TableCell>
                      <Badge variant={statusVariant(job.status)}>{job.status}</Badge>
                    </TableCell>
                    <TableCell>{new Date(job.createdAt).toLocaleDateString()}</TableCell>
                    <TableCell className="space-x-1">
                      <Button variant="ghost" size="icon" asChild title="View">
                        <Link href={`/jobs/${job.id}`}><Eye className="h-4 w-4" /></Link>
                      </Button>
                      {(job.status === "running" || job.status === "pending") && (
                        <Button variant="ghost" size="icon" onClick={() => cancelJob(job.id)} title="Cancel">
                          <XCircle className="h-4 w-4" />
                        </Button>
                      )}
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
