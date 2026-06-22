"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Dialog, DialogContent, DialogDescription, DialogFooter,
  DialogHeader, DialogTitle,
} from "@/components/ui/dialog";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Skeleton } from "@/components/ui/skeleton";
import { MappingBuilder } from "@/components/forms/MappingBuilder";
import { api } from "@/lib/api";
import type { Mapping } from "@/types";
import { Plus, Pencil, Trash2 } from "lucide-react";
import { toast } from "@/hooks/use-toast";
import { ConfirmDialog } from "@/components/ui/confirm-dialog";

export default function MappingsPage() {
  const [mappings, setMappings] = useState<Mapping[]>([]);
  const [loading, setLoading] = useState(true);
  const [isOpen, setIsOpen] = useState(false);
  const [editingMapping, setEditingMapping] = useState<Mapping | null>(null);
  const [confirmDelete, setConfirmDelete] = useState<string | null>(null);

  const fetchMappings = () => {
    setLoading(true);
    api.get<Mapping[]>("/mappings").then((res) => {
      setMappings(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  };

  useEffect(() => { fetchMappings(); }, []);

  const openCreate = () => {
    setEditingMapping(null);
    setIsOpen(true);
  };

  const openEdit = (m: Mapping) => {
    setEditingMapping(m);
    setIsOpen(true);
  };

  const handleDelete = async (id: string) => {
    await api.delete(`/mappings/${id}`);
    toast({ title: "Mapping deleted", variant: "success" });
    fetchMappings();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Mappings</h1>
          <p className="text-muted-foreground">Map source data fields to target schemas.</p>
        </div>
        <div className="space-x-2">
          <Button onClick={openCreate}><Plus className="mr-2 h-4 w-4" />Create Mapping</Button>
        </div>
      </div>

      <Card>
        <CardHeader><CardTitle>All Mappings</CardTitle><CardDescription>{mappings.length} mappings defined.</CardDescription></CardHeader>
        <CardContent className="p-0">
          {loading ? (
            <div className="p-4 space-y-3">{[1, 2].map((i) => <Skeleton key={i} className="h-10 w-full" />)}</div>
          ) : mappings.length === 0 ? (
            <p className="text-sm text-muted-foreground p-6 text-center">No mappings yet.</p>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Name</TableHead>
                  <TableHead>Source Format</TableHead>
                  <TableHead>Target Schema</TableHead>
                  <TableHead>Created</TableHead>
                  <TableHead className="w-[120px]">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {mappings.map((m) => (
                  <TableRow key={m.id}>
                    <TableCell className="font-medium">{m.name}</TableCell>
                    <TableCell className="uppercase">{m.sourceFormat}</TableCell>
                    <TableCell>{m.targetSchemaId}</TableCell>
                    <TableCell>{new Date(m.createdAt).toLocaleDateString()}</TableCell>
                    <TableCell className="space-x-1">
                      <Button variant="ghost" size="icon" onClick={() => openEdit(m)} title="Edit">
                        <Pencil className="h-4 w-4" />
                      </Button>
                      <Button variant="ghost" size="icon" onClick={() => setConfirmDelete(m.id)} title="Delete">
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

      <Dialog open={isOpen} onOpenChange={setIsOpen}>
        <DialogContent className="max-w-4xl">
          <DialogHeader>
            <DialogTitle>{editingMapping ? "Edit" : "New"} Mapping</DialogTitle>
            <DialogDescription>Map source fields to target schema fields.</DialogDescription>
          </DialogHeader>
          <MappingBuilder initialData={editingMapping} onSave={() => { setIsOpen(false); fetchMappings(); toast({ title: editingMapping ? "Mapping updated" : "Mapping created", variant: "success" }); }} />
          <DialogFooter><Button variant="ghost" onClick={() => setIsOpen(false)}>Close</Button></DialogFooter>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={!!confirmDelete}
        onOpenChange={() => setConfirmDelete(null)}
        onConfirm={() => handleDelete(confirmDelete!)}
        title="Delete Mapping"
        message="Are you sure you want to delete this mapping? This action cannot be undone."
      />
    </div>
  );
}
