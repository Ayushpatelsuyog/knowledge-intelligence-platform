"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Dialog, DialogContent, DialogDescription, DialogFooter,
  DialogHeader, DialogTitle,
} from "@/components/ui/dialog";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import { OutputTemplateBuilder } from "@/components/forms/OutputTemplateBuilder";
import { api } from "@/lib/api";
import type { OutputTemplate } from "@/types";
import { Plus, Pencil, Trash2 } from "lucide-react";
import { toast } from "@/hooks/use-toast";
import { ConfirmDialog } from "@/components/ui/confirm-dialog";

export default function OutputTemplatesPage() {
  const [templates, setTemplates] = useState<OutputTemplate[]>([]);
  const [loading, setLoading] = useState(true);
  const [isOpen, setIsOpen] = useState(false);
  const [editingTemplate, setEditingTemplate] = useState<OutputTemplate | null>(null);
  const [confirmDelete, setConfirmDelete] = useState<string | null>(null);

  const fetchTemplates = () => {
    setLoading(true);
    api.get<OutputTemplate[]>("/output-templates").then((res) => {
      setTemplates(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  };

  useEffect(() => { fetchTemplates(); }, []);

  const openCreate = () => {
    setEditingTemplate(null);
    setIsOpen(true);
  };

  const openEdit = (t: OutputTemplate) => {
    setEditingTemplate(t);
    setIsOpen(true);
  };

  const handleDelete = async (id: string) => {
    await api.delete(`/output-templates/${id}`);
    toast({ title: "Template deleted", variant: "success" });
    fetchTemplates();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Output Templates</h1>
          <p className="text-muted-foreground">Define output formats for extracted data.</p>
        </div>
        <Button onClick={openCreate}><Plus className="mr-2 h-4 w-4" />Create Template</Button>
      </div>

      <Dialog open={isOpen} onOpenChange={setIsOpen}>
        <DialogContent className="max-w-2xl">
          <DialogHeader>
            <DialogTitle>{editingTemplate ? "Edit" : "New"} Output Template</DialogTitle>
            <DialogDescription>Configure the output format and structure.</DialogDescription>
          </DialogHeader>
          <OutputTemplateBuilder initialData={editingTemplate} onSave={() => { setIsOpen(false); fetchTemplates(); toast({ title: editingTemplate ? "Template updated" : "Template created", variant: "success" }); }} />
          <DialogFooter><Button variant="ghost" onClick={() => setIsOpen(false)}>Close</Button></DialogFooter>
        </DialogContent>
      </Dialog>

      <Card>
        <CardHeader><CardTitle>All Templates</CardTitle><CardDescription>{templates.length} templates defined.</CardDescription></CardHeader>
        <CardContent className="p-0">
          {loading ? (
            <div className="p-4 space-y-3">{[1, 2].map((i) => <Skeleton key={i} className="h-10 w-full" />)}</div>
          ) : templates.length === 0 ? (
            <p className="text-sm text-muted-foreground p-6 text-center">No templates yet.</p>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Name</TableHead>
                  <TableHead>Format</TableHead>
                  <TableHead>Created</TableHead>
                  <TableHead className="w-[120px]">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {templates.map((t) => (
                  <TableRow key={t.id}>
                    <TableCell className="font-medium">{t.name}</TableCell>
                    <TableCell><Badge variant="outline" className="uppercase">{t.format}</Badge></TableCell>
                    <TableCell>{new Date(t.createdAt).toLocaleDateString()}</TableCell>
                    <TableCell className="space-x-1">
                      <Button variant="ghost" size="icon" onClick={() => openEdit(t)} title="Edit">
                        <Pencil className="h-4 w-4" />
                      </Button>
                      <Button variant="ghost" size="icon" onClick={() => setConfirmDelete(t.id)} title="Delete">
                        <Trash2 className="h-4 w-4" />
                      </Button>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>

      <ConfirmDialog
        open={!!confirmDelete}
        onOpenChange={() => setConfirmDelete(null)}
        onConfirm={() => handleDelete(confirmDelete!)}
        title="Delete Template"
        message="Are you sure you want to delete this output template? This action cannot be undone."
      />
    </div>
  );
}
