"use client";

import { useState, useEffect, useCallback } from "react";

type ToastVariant = "default" | "destructive" | "success";

interface Toast {
  id: string;
  title: string;
  description?: string;
  variant?: ToastVariant;
  duration?: number;
}

interface ToastOptions {
  title: string;
  description?: string;
  variant?: ToastVariant;
  duration?: number;
}

type Listener = (toasts: Toast[]) => void;

let toasts: Toast[] = [];
let listeners: Listener[] = [];
let genId = 0;

function emit() {
  listeners.forEach((l) => l([...toasts]));
}

function addToast(opts: ToastOptions) {
  const id = String(++genId);
  const duration = opts.duration ?? 4000;
  const toast: Toast = { id, ...opts, variant: opts.variant || "default", duration };
  toasts = [...toasts, toast];
  emit();
  if (duration > 0) {
    setTimeout(() => removeToast(id), duration);
  }
  return id;
}

function removeToast(id: string) {
  toasts = toasts.filter((t) => t.id !== id);
  emit();
}

export function toast(opts: ToastOptions) {
  return addToast(opts);
}

export function useToast() {
  const [state, setState] = useState<Toast[]>([]);

  useEffect(() => {
    listeners.push(setState);
    setState([...toasts]);
    return () => {
      listeners = listeners.filter((l) => l !== setState);
    };
  }, []);

  return { toasts: state, toast: addToast, dismiss: removeToast };
}
