import { useTranslation } from "react-i18next";

interface ConfirmDialogProps {
  title: string;
  message: string;
  isOpen: boolean;
  onConfirm: () => void;
  onCancel: () => void;
  confirmLabel?: string;
  cancelLabel?: string;
}

export function ConfirmDialog({
  title,
  message,
  isOpen,
  onConfirm,
  onCancel,
  confirmLabel,
  cancelLabel,
}: ConfirmDialogProps) {
  const { t } = useTranslation();
  
  if (!isOpen) return null;
  
  return (
    <div 
      className="fixed inset-0 z-50 flex items-center justify-center"
      style={{
        background: "rgba(0, 0, 0, 0.5)",
      }}
      onClick={onCancel}
    >
      <div
        className="bg-bg-elevated rounded-lg shadow-xl w-full max-w-sm mx-4 p-6"
        style={{
          borderColor: "var(--color-border)",
        }}
        onClick={e => e.stopPropagation()}
      >
        <h3 className="text-lg font-medium mb-3">{title}</h3>
        <p className="text-sm text-muted mb-6">{message}</p>
        <div className="flex justify-end gap-3">
          <button
            type="button"
            className="btn-secondary px-4 py-2 rounded text-sm"
            onClick={onCancel}
          >
            {cancelLabel || t("common.cancel")}
          </button>
          <button
            type="button"
            className="btn-primary px-4 py-2 rounded text-sm"
            onClick={onConfirm}
          >
            {confirmLabel || t("common.confirm")}
          </button>
        </div>
      </div>
    </div>
  );
}