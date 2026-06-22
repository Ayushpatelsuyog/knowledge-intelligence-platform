"use client";

import { useState, useCallback } from "react";
import { api } from "@/lib/api";
import type { Document } from "@/types";

export function useDocuments() {
  const [documents, setDocuments] = useState<Document[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState<Record<string, number>>({});
  const [error, setError] = useState<string | null>(null);

  const fetchDocuments = useCallback(async (knowledgeBaseId?: string) => {
    setIsLoading(true);
    setError(null);
    try {
      const params = knowledgeBaseId ? { knowledgeBaseId } : {};
      const response = await api.get<Document[]>("/documents", { params });
      setDocuments(response.data);
    } catch (error) {
      const msg = "Failed to fetch documents";
      console.error(msg, error);
      setError(msg);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const fetchDocumentById = useCallback(async (documentId: string) => {
    try {
      const response = await api.get<Document>(`/documents/${documentId}`);
      return response.data;
    } catch (error) {
      console.error(`Failed to fetch document ${documentId}:`, error);
      throw error;
    }
  }, []);

  const uploadDocuments = useCallback(async (files: File[], knowledgeBaseId: string) => {
    const uploadPromises = files.map(async (file) => {
      try {
        const response = await api.post<Document>("/documents/upload", { files, knowledgeBaseId });
        return response.data;
      } catch (error) {
        console.error(`Failed to upload ${file.name}:`, error);
        throw error;
      }
    });

    const results = await Promise.allSettled(uploadPromises);
    const successful = results
      .filter((r): r is PromiseFulfilledResult<Document> => r.status === "fulfilled")
      .map((r) => r.value);
    setDocuments((prev) => [...successful, ...prev]);
    return results;
  }, []);

  const deleteDocument = useCallback(async (documentId: string) => {
    try {
      await api.delete(`/documents/${documentId}`);
      setDocuments((prev) => prev.filter((d) => d.id !== documentId));
    } catch (error) {
      console.error(`Failed to delete document ${documentId}:`, error);
      throw error;
    }
  }, []);

  const approveDocument = useCallback(async (documentId: string) => {
    try {
      const response = await api.put<Document>(`/documents/${documentId}/approve`);
      setDocuments((prev) =>
        prev.map((d) => (d.id === documentId ? { ...d, ...response.data } : d))
      );
      return response.data;
    } catch (error) {
      console.error(`Failed to approve document ${documentId}:`, error);
      throw error;
    }
  }, []);

  const rejectDocument = useCallback(async (documentId: string) => {
    try {
      const response = await api.put<Document>(`/documents/${documentId}/reject`);
      setDocuments((prev) =>
        prev.map((d) => (d.id === documentId ? { ...d, ...response.data } : d))
      );
      return response.data;
    } catch (error) {
      console.error(`Failed to reject document ${documentId}:`, error);
      throw error;
    }
  }, []);

  return { documents, isLoading, error, uploadProgress, fetchDocuments, fetchDocumentById, uploadDocuments, deleteDocument, approveDocument, rejectDocument };
}
