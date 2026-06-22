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
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Skeleton } from "@/components/ui/skeleton";
import { api } from "@/lib/api";
import type { Schema } from "@/types";
import Link from "next/link";
import { Trash2 } from "lucide-react";
import { toast } from "@/hooks/use-toast";
import { ConfirmDialog } from "@/components/ui/confirm-dialog";

export default function SchemasPage() {
  const [isOpen, setIsOpen] = useState(false);
  const [schemas, setSchemas] = useState<Schema[]>([]);
  const [loading, setLoading] = useState(true);
  const [name, setName] = useState("");
  const [confirmDelete, setConfirmDelete] = useState<string | null>(null);

  const fetchSchemas = () => {
    api.get<Schema[]>("/schemas").then((res) => {
      setSchemas(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  };

  useEffect(() => { fetchSchemas(); }, []);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.post("/schemas", { name });
    toast({ title: "Schema created", variant: "success" });
    fetchSchemas();
    setIsOpen(false);
    setName("");
  };

  const handleDelete = async (id: string) => {
    await api.delete(`/schemas/${id}`);
    toast({ title: "Schema deleted", variant: "success" });
    fetchSchemas();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Schemas</h1>
          <p className="text-muted-foreground">Define extraction schemas and field structures.</p>
        </div>
        <Dialog open={isOpen} onOpenChange={setIsOpen}>
          <DialogTrigger asChild><Button>Create Schema</Button></DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Create Schema</DialogTitle>
              <DialogDescription>Start a new extraction schema.</DialogDescription>
            </DialogHeader>
            <form onSubmit={handleCreate} className="space-y-4">
              <div className="space-y-2">
                <Label htmlFor="schema-name">Name</Label>
                <Input id="schema-name" value={name} onChange={(e) => setName(e.target.value)} required />
              </div>
              <DialogFooter><Button type="submit">Create &rarr;</Button></DialogFooter>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      <Card>
        <CardHeader><CardTitle>All Schemas</CardTitle><CardDescription>{schemas.length} schemas defined.</CardDescription></CardHeader>
        <CardContent className="p-0">
          {loading ? (
            <div className="p-4 space-y-3">{[1, 2].map((i) => <Skeleton key={i} className="h-10 w-full" />)}</div>
          ) : schemas.length === 0 ? (
            <p className="text-sm text-muted-foreground p-6 text-center">No schemas yet.</p>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Name</TableHead>
                  <TableHead>Fields</TableHead>
                  <TableHead>Created</TableHead>
                  <TableHead className="w-[120px]">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {schemas.map((schema) => (
                  <TableRow key={schema.id}>
                    <TableCell className="font-medium">
                      <Link href={`/schemas/${schema.id}`} className="hover:underline">{schema.name}</Link>
                    </TableCell>
                    <TableCell>{schema.fields.length}</TableCell>
                    <TableCell>{new Date(schema.createdAt).toLocaleDateString()}</TableCell>
                    <TableCell className="space-x-1">
                      <Button variant="ghost" size="sm" asChild>
                        <Link href={`/schemas/${schema.id}`}>Edit</Link>
                      </Button>
                      <Button variant="ghost" size="icon" onClick={() => setConfirmDelete(schema.id)} title="Delete">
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
        title="Delete Schema"
        message="Are you sure you want to delete this schema? This action cannot be undone."
      />
    </div>
  );
}
