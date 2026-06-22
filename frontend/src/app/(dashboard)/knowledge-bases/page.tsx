"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  Dialog, DialogContent, DialogDescription, DialogFooter,
  DialogHeader, DialogTitle, DialogTrigger,
} from "@/components/ui/dialog";
import { KnowledgeBaseManager } from "@/components/data/KnowledgeBaseManager";
import { api } from "@/lib/api";
import type { KnowledgeBase } from "@/types";
import { toast } from "@/hooks/use-toast";
import { ConfirmDialog } from "@/components/ui/confirm-dialog";

export default function KnowledgeBasesPage() {
  const [isOpen, setIsOpen] = useState(false);
  const [kbs, setKbs] = useState<KnowledgeBase[]>([]);
  const [loading, setLoading] = useState(true);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [confirmDelete, setConfirmDelete] = useState<string | null>(null);

  const fetchKbs = () => {
    api.get<KnowledgeBase[]>("/knowledge-bases").then((res) => {
      setKbs(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  };

  useEffect(() => { fetchKbs(); }, []);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.post("/knowledge-bases", { name, description });
    toast({ title: "Knowledge base created", variant: "success" });
    fetchKbs();
    setIsOpen(false);
    setName("");
    setDescription("");
  };

  const handleDelete = async (id: string) => {
    await api.delete(`/knowledge-bases/${id}`);
    toast({ title: "Knowledge base deleted", variant: "success" });
    fetchKbs();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Knowledge Bases</h1>
          <p className="text-muted-foreground">Manage document collections for extraction.</p>
        </div>
        <Dialog open={isOpen} onOpenChange={setIsOpen}>
          <DialogTrigger asChild><Button>Create Knowledge Base</Button></DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Create Knowledge Base</DialogTitle>
              <DialogDescription>Create a new knowledge base to store and index documents.</DialogDescription>
            </DialogHeader>
            <form onSubmit={handleCreate} className="space-y-4">
              <div className="space-y-2">
                <Label htmlFor="kb-name">Name</Label>
                <Input id="kb-name" value={name} onChange={(e) => setName(e.target.value)} required />
              </div>
              <div className="space-y-2">
                <Label htmlFor="kb-desc">Description</Label>
                <Input id="kb-desc" value={description} onChange={(e) => setDescription(e.target.value)} />
              </div>
              <DialogFooter><Button type="submit">Create</Button></DialogFooter>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      {loading ? (
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {[1, 2, 3].map((i) => (
            <Card key={i}>
              <CardHeader><CardTitle className="h-5 bg-muted rounded w-32">&nbsp;</CardTitle></CardHeader>
              <CardContent><div className="h-4 bg-muted rounded w-24">&nbsp;</div></CardContent>
            </Card>
          ))}
        </div>
      ) : (
        <KnowledgeBaseManager knowledgeBases={kbs} onDelete={(id) => setConfirmDelete(id)} />
      )}

      <ConfirmDialog
        open={!!confirmDelete}
        onOpenChange={() => setConfirmDelete(null)}
        onConfirm={() => handleDelete(confirmDelete!)}
        title="Delete Knowledge Base"
        message="Are you sure you want to delete this knowledge base? This action cannot be undone."
      />
    </div>
  );
}
