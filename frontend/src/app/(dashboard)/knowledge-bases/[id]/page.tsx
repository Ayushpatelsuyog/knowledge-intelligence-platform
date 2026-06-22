"use client";

import { useState, useEffect } from "react";
import { useParams } from "next/navigation";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { DocumentUploader } from "@/components/data/DocumentUploader";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { api } from "@/lib/api";
import type { KnowledgeBase, Document } from "@/types";

const statusVariant = (s: string) => {
  switch (s) {
    case "approved": case "active": return "default";
    case "indexed": case "indexing": return "secondary";
    case "rejected": return "destructive";
    default: return "outline";
  }
};

export default function KnowledgeBaseDetailPage() {
  const params = useParams();
  const kbId = params.id as string;
  const [kb, setKb] = useState<KnowledgeBase | null>(null);
  const [docs, setDocs] = useState<Document[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      api.get<KnowledgeBase>(`/knowledge-bases/${kbId}`),
      api.get<Document[]>("/documents", { params: { knowledgeBaseId: kbId } }),
    ]).then(([kbRes, docRes]) => {
      setKb(kbRes.data);
      setDocs(docRes.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [kbId]);

  const handleApprove = async (docId: string) => {
    await api.put(`/documents/${docId}/approve`);
    const res = await api.get<Document[]>("/documents", { params: { knowledgeBaseId: kbId } });
    setDocs(res.data);
  };

  const handleReject = async (docId: string) => {
    await api.put(`/documents/${docId}/reject`);
    const res = await api.get<Document[]>("/documents", { params: { knowledgeBaseId: kbId } });
    setDocs(res.data);
  };

  if (loading) {
    return (
      <div className="space-y-6">
        <Skeleton className="h-8 w-64" />
        <Skeleton className="h-64" />
      </div>
    );
  }

  if (!kb) {
    return <div className="space-y-6"><h1 className="text-3xl font-bold">Knowledge Base Not Found</h1></div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">{kb.name}</h1>
          <p className="text-muted-foreground">{kb.description}</p>
        </div>
        <Badge variant={statusVariant(kb.status)}>{kb.status}</Badge>
      </div>

      <Tabs defaultValue="documents" className="w-full">
        <TabsList>
          <TabsTrigger value="documents">Documents ({docs.length})</TabsTrigger>
          <TabsTrigger value="upload">Upload</TabsTrigger>
          <TabsTrigger value="settings">Settings</TabsTrigger>
        </TabsList>
        <TabsContent value="documents" className="space-y-4">
          <Card>
            <CardHeader><CardTitle>Documents</CardTitle><CardDescription>Manage documents in this knowledge base.</CardDescription></CardHeader>
            <CardContent className="p-0">
              {docs.length === 0 ? (
                <p className="text-sm text-muted-foreground p-6 text-center">No documents yet. Upload one to get started.</p>
              ) : (
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Name</TableHead>
                      <TableHead>Status</TableHead>
                      <TableHead>Uploaded By</TableHead>
                      <TableHead>Date</TableHead>
                      <TableHead className="w-[200px]">Actions</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {docs.map((doc) => (
                      <TableRow key={doc.id}>
                        <TableCell className="font-medium">{doc.name}</TableCell>
                        <TableCell><Badge variant={statusVariant(doc.status)}>{doc.status}</Badge></TableCell>
                        <TableCell>{doc.uploadedBy}</TableCell>
                        <TableCell>{new Date(doc.createdAt).toLocaleDateString()}</TableCell>
                        <TableCell className="space-x-2">
                          <Button size="sm" variant="outline" onClick={() => handleApprove(doc.id)}>Approve</Button>
                          <Button size="sm" variant="destructive" onClick={() => handleReject(doc.id)}>Reject</Button>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              )}
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="upload">
          <DocumentUploader knowledgeBaseId={kbId} />
        </TabsContent>
        <TabsContent value="settings">
          <Card>
            <CardHeader><CardTitle>Settings</CardTitle><CardDescription>Configure knowledge base options.</CardDescription></CardHeader>
            <CardContent>
              <p className="text-muted-foreground">Knowledge base settings will be available here.</p>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
