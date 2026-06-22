/*
  FILE: frontend/src/components/data/DocumentUploader.tsx
  PURPOSE: Drag-and-drop document uploader for knowledge bases. Supports multiple files with progress tracking and status feedback.

  PRD SECTION: 12.2 Key Pages & Components (Knowledge Base Page), 3.2 In Scope, 5.1 Tenant Isolation

  WHAT TO BUILD:
    - Drag-and-drop zone with visual feedback on hover.
    - File input fallback for browsing files.
    - File type and size validation against FILE_UPLOAD constants.
    - Display selected file list with file name, size, and per-file upload progress.
    - Upload button that triggers multipart upload to backend.
    - Post-upload: show success/failure per file; clear completed uploads.

  KEY REQUIREMENTS:
    - Auth: Only authenticated users with tenant access can upload.
    - Tenant context: Documents are uploaded into a specific knowledgeBaseId within the current tenant.
    - Validation: Reject files over 50MB or outside accepted MIME types (PDF, DOCX, TXT, CSV, XLS, XLSX, PNG, JPEG).
    - Error handling: Surface upload failures per file with retry option.
    - Accessibility: Keyboard-accessible file input; ARIA labels on drop zone.

  TYPES / INTERFACES:
    - Props: { knowledgeBaseId: string }
    - Document (from @/types): { id, name, fileType, fileSize, knowledgeBaseId, tenantId, status, pageCount?, uploadedBy, createdAt, updatedAt }
    - useDocuments return: { uploadDocuments, uploadProgress: Record<string, number> }

  DEPENDENCIES:
    - react (useCallback, useState)
    - @/hooks/useDocuments
    - @/components/ui/button, card, progress
    - lucide-react (Upload, File)

  ACCEPTANCE CRITERIA:
    [ ] Drag-and-drop zone highlights on drag over.
    [ ] Invalid files are rejected with clear error message.
    [ ] Selected files are listed with name and size.
    [ ] Upload progress bar updates per file during upload.
    [ ] Successful uploads clear the file list or show success state.
    [ ] Failed uploads show error and allow retry.
    [ ] Uses FormData and multipart/form-data for API upload.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { useCallback, useState } from "react";
import { useDocuments } from "@/hooks/useDocuments";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Upload, File } from "lucide-react";

interface DocumentUploaderProps {
  knowledgeBaseId: string;
}

export function DocumentUploader({ knowledgeBaseId }: DocumentUploaderProps) {
  const { uploadDocuments, uploadProgress } = useDocuments();
  const [isDragOver, setIsDragOver] = useState(false);
  const [files, setFiles] = useState<File[]>([]);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(true);
  }, []);

  const handleDragLeave = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
    if (e.dataTransfer.files) {
      setFiles(Array.from(e.dataTransfer.files));
    }
  }, []);

  const handleFileSelect = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFiles(Array.from(e.target.files));
    }
  }, []);

  const handleUpload = async () => {
    if (files.length === 0) return;
    await uploadDocuments(files, knowledgeBaseId);
    setFiles([]);
  };

  return (
    <div className="space-y-4">
      <Card
        className={`border-2 border-dashed p-8 text-center transition-colors ${
          isDragOver ? "border-primary bg-primary/5" : "border-muted"
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <div className="flex flex-col items-center gap-2">
          <Upload className="h-8 w-8 text-muted-foreground" />
          <p className="text-sm font-medium">Drag and drop files here</p>
          <p className="text-xs text-muted-foreground">or</p>
          <label htmlFor="file-upload">
            <Button variant="outline" size="sm" className="cursor-pointer" asChild>
              <span>Browse Files</span>
            </Button>
          </label>
          <input
            id="file-upload"
            type="file"
            multiple
            className="hidden"
            onChange={handleFileSelect}
          />
        </div>
      </Card>

      {files.length > 0 && (
        <div className="space-y-2">
          {files.map((file) => (
            <Card key={file.name} className="flex items-center justify-between p-3">
              <div className="flex items-center gap-2">
                <File className="h-4 w-4 text-muted-foreground" />
                <span className="text-sm font-medium">{file.name}</span>
                <span className="text-xs text-muted-foreground">
                  ({(file.size / 1024).toFixed(1)} KB)
                </span>
              </div>
              {uploadProgress[file.name] !== undefined && (
                <div className="w-24">
                  <Progress value={uploadProgress[file.name]} className="h-2" />
                </div>
              )}
            </Card>
          ))}
          <Button onClick={handleUpload} className="w-full">
            Upload {files.length} file{files.length > 1 ? "s" : ""}
          </Button>
        </div>
      )}
    </div>
  );
}
