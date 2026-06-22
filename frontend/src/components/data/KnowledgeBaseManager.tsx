"use client";

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import { Trash2 } from "lucide-react";
import type { KnowledgeBase } from "@/types";

interface Props {
  knowledgeBases: KnowledgeBase[];
  onDelete?: (id: string) => void;
}

const statusVariant = (status: string) => {
  switch (status) {
    case "active": return "default";
    case "indexing": return "secondary";
    case "error": return "destructive";
    default: return "outline";
  }
};

export function KnowledgeBaseManager({ knowledgeBases, onDelete }: Props) {
  if (knowledgeBases.length === 0) {
    return (
      <Card>
        <CardContent className="p-6 text-center">
          <p className="text-sm text-muted-foreground">No knowledge bases yet. Create one to get started.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      {knowledgeBases.map((kb) => (
        <Card key={kb.id} className="hover:border-primary/50 transition-colors">
          <CardHeader>
            <div className="flex items-center justify-between">
              <CardTitle className="text-lg">
                <Link href={`/knowledge-bases/${kb.id}`} className="hover:underline">{kb.name}</Link>
              </CardTitle>
              <div className="flex items-center gap-2">
                <Badge variant={statusVariant(kb.status)}>{kb.status}</Badge>
                {onDelete && (
                  <Button variant="ghost" size="icon" onClick={() => onDelete(kb.id)} title="Delete">
                    <Trash2 className="h-4 w-4" />
                  </Button>
                )}
              </div>
            </div>
            <CardDescription>{kb.description}</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="text-sm text-muted-foreground">
              {kb.documentCount} document{kb.documentCount !== 1 ? "s" : ""}
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
