/*
  FILE: frontend/src/components/visualization/GraphPreview.tsx
  PURPOSE: Placeholder and integration point for Neo4j knowledge graph visualization within a knowledge base detail page.

  PRD SECTION: 12.1 Project Structure, 12.2 Key Pages & Components, 4.2 Technology Stack (Graph DB: Neo4j)

  WHAT TO BUILD:
    - Render a card with title and description referencing the knowledgeBaseId.
    - Provide a mountable container for a graph visualization library.
    - Integrate with a Neo4j graph rendering library (e.g., react-force-graph-2d, neo4j-driver, or D3).
    - Fetch graph data (nodes and relationships) from backend for the given knowledgeBaseId.
    - Support zoom, pan, and node selection interactions.
    - Show node details on click/hover (labels, properties, tenant_id).

  KEY REQUIREMENTS:
    - Tenant context: Graph data must be filtered by tenant_id; never show cross-tenant nodes.
    - Auth: Only authenticated users with KB read access can view.
    - Performance: Large graphs must be lazily loaded or paginated; consider node count limits.
    - Error handling: Handle missing knowledgeBaseId, empty graphs, and API failures gracefully.

  TYPES / INTERFACES:
    - Props: { knowledgeBaseId?: string }
    - GraphNode: { id, labels: string[], properties: Record<string, unknown> }
    - GraphRelationship: { id, type: string, startNodeId: string, endNodeId: string, properties?: Record<string, unknown> }

  DEPENDENCIES:
    - @/components/ui/card
    - Optional: react-force-graph-2d, d3, or neo4j-driver
    - react (useState, useEffect) for data fetching

  ACCEPTANCE CRITERIA:
    [ ] Renders placeholder when no knowledgeBaseId is provided.
    [ ] Fetches and displays graph nodes and relationships for the KB.
    [ ] Nodes are interactive (hover/click shows details).
    [ ] Graph is responsive to container size.
    [ ] Handles empty graph state with informative message.
    [ ] Tenant isolation enforced in data fetch.
    [ ] Does not crash on missing or malformed graph data.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";

interface GraphPreviewProps {
  knowledgeBaseId?: string;
}

export function GraphPreview({ knowledgeBaseId }: GraphPreviewProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Knowledge Graph</CardTitle>
        <CardDescription>
          Neo4j graph visualization for knowledge base {knowledgeBaseId}.
        </CardDescription>
      </CardHeader>
      <CardContent>
        {/* TODO: Integrate neo4j visualization library (e.g., react-force-graph-2d or neo4j-browser) */}
        <div className="flex h-[400px] items-center justify-center rounded-md border bg-muted/20">
          <div className="text-center space-y-2">
            <p className="text-sm font-medium text-muted-foreground">Graph Preview</p>
            <p className="text-xs text-muted-foreground">
              Neo4j graph visualization will be rendered here.
            </p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
