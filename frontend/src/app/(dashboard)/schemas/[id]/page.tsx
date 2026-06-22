"use client";

import { useState, useEffect } from "react";
import { useParams } from "next/navigation";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { SchemaBuilder } from "@/components/forms/SchemaBuilder";
import { api } from "@/lib/api";
import type { Schema } from "@/types";

export default function SchemaDetailPage() {
  const params = useParams();
  const schemaId = params.id as string;
  const [schema, setSchema] = useState<Schema | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get<Schema>(`/schemas/${schemaId}`).then((res) => {
      setSchema(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [schemaId]);

  const handleSave = async (fields: unknown[]) => {
    console.log("Saving schema fields:", fields);
  };

  if (loading) {
    return <div className="space-y-6"><Skeleton className="h-8 w-64" /><Skeleton className="h-64" /></div>;
  }

  if (!schema) {
    return <div className="space-y-6"><h1 className="text-3xl font-bold">Schema Not Found</h1></div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">{schema.name}</h1>
          <p className="text-muted-foreground">{schema.description || "No description"}</p>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Visual Builder</CardTitle>
          <CardDescription>Add and configure fields for your extraction schema.</CardDescription>
        </CardHeader>
        <CardContent>
          <SchemaBuilder schemaId={schemaId} initialFields={schema.fields} onSave={handleSave} />
        </CardContent>
      </Card>
    </div>
  );
}
