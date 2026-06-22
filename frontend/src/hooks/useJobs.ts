"use client";

import { useState, useCallback, useEffect, useRef } from "react";
import { api } from "@/lib/api";
import type { Job, JobProgress } from "@/types";

export function useJobs() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [currentJob, setCurrentJob] = useState<Job | null>(null);
  const [progress, setProgress] = useState<JobProgress | null>(null);
  const eventSourceRef = useRef<EventSource | null>(null);

  const fetchJobs = useCallback(async (params?: Record<string, unknown>) => {
    setIsLoading(true);
    try {
      const response = await api.get<Job[]>("/jobs", { params });
      setJobs(response.data);
    } catch (error) {
      console.error("Failed to fetch jobs:", error);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const fetchJobById = useCallback(async (jobId: string) => {
    try {
      const response = await api.get<Job>(`/jobs/${jobId}`);
      setCurrentJob(response.data);
      return response.data;
    } catch (error) {
      console.error(`Failed to fetch job ${jobId}:`, error);
      throw error;
    }
  }, []);

  const submitJob = useCallback(async (jobData: Partial<Job>) => {
    try {
      const response = await api.post<Job>("/jobs", jobData);
      setJobs((prev) => [response.data, ...prev]);
      return response.data;
    } catch (error) {
      console.error("Failed to submit job:", error);
      throw error;
    }
  }, []);

  const cancelJob = useCallback(async (jobId: string) => {
    try {
      await api.put(`/jobs/${jobId}/cancel`);
      setJobs((prev) =>
        prev.map((j) => (j.id === jobId ? { ...j, status: "cancelled" as const } : j))
      );
    } catch (error) {
      console.error(`Failed to cancel job ${jobId}:`, error);
      throw error;
    }
  }, []);

  const subscribeToProgress = useCallback((jobId: string) => {
    if (eventSourceRef.current) eventSourceRef.current.close();
    const sseUrl = `${process.env.NEXT_PUBLIC_API_URL || ""}/api/jobs/${jobId}/progress`;
    const es = new EventSource(sseUrl);
    eventSourceRef.current = es;
    es.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data) as JobProgress;
        setProgress(data);
      } catch (err) {
        console.error("Failed to parse SSE data:", err);
      }
    };
    es.onerror = () => es.close();
    return () => es.close();
  }, []);

  useEffect(() => {
    return () => { if (eventSourceRef.current) eventSourceRef.current.close(); };
  }, []);

  return { jobs, isLoading, currentJob, progress, fetchJobs, fetchJobById, submitJob, cancelJob, subscribeToProgress };
}
