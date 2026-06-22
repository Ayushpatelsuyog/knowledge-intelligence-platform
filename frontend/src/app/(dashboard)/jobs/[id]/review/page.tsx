"use client";

import { useParams } from "next/navigation";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { ReviewPanel } from "@/components/data/ReviewPanel";

export default function JobReviewPage() {
  const params = useParams();
  const jobId = params.id as string;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Human Review</h1>
          <p className="text-muted-foreground">Review and correct extractions for job {jobId}.</p>
        </div>
        <div className="space-x-2">
          <Button variant="outline">Reject All</Button>
          <Button>Approve All</Button>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Extractions</CardTitle>
          <CardDescription>Hover over values to see evidence and confidence scores.</CardDescription>
        </CardHeader>
        <CardContent>
          <ReviewPanel jobId={jobId} />
        </CardContent>
      </Card>
    </div>
  );
}
