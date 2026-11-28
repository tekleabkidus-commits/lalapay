'use client';
import React, { createContext, useContext } from 'react';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { Checkbox } from '@/components/ui/checkbox';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';
import {
  ArrowUpRight,
  Check,
  ChevronRight,
  Copy,
  Search,
  Inbox,
} from 'lucide-react';
import { type DemoState, type Realm, type Command, title } from './demo-engine';
export type DemoContextType = {
  s: DemoState;
  setS: React.Dispatch<React.SetStateAction<DemoState>>;
  realm: Realm;
  actor: string;
  agent: string;
  page: string;
  nav: (page: string, realm?: Realm) => void;
  run: (c: Command, onError?: (message: string) => void) => boolean;
  notice: (msg: string) => void;
  detail: (id: string) => void;
  action: (type: string, id?: string) => void;
  scenario: (key: string) => void;
};
export const DemoContext = createContext<DemoContextType>(null!);
export const useDemo = () => useContext(DemoContext);
export function Btn({
  children,
  secondary = false,
  danger = false,
  className = '',
  ...props
}: React.ComponentProps<typeof Button> & {
  secondary?: boolean;
  danger?: boolean;
}) {
  return (
    <Button
      {...props}
      variant={danger ? 'destructive' : secondary ? 'outline' : 'default'}
      className={`demo-button ${className}`}
    >
      {children}
    </Button>
  );
}
export function Picker({
  value,
  onChange,
  options,
  label,
  className = '',
}: {
  value: string;
  onChange: (v: string) => void;
  options: (string | { value: string; label: string })[];
  label: string;
  className?: string;
}) {
  return (
    <Select
      value={value}
      onValueChange={(v) => v !== null && onChange(String(v))}
    >
      <SelectTrigger className={`picker ${className}`} aria-label={label}>
        <SelectValue />
      </SelectTrigger>
      <SelectContent>
        {options.map((o) => {
          const v = typeof o === 'string' ? o : o.value;
          return (
            <SelectItem key={v} value={v}>
              {typeof o === 'string' ? o : o.label}
            </SelectItem>
          );
        })}
      </SelectContent>
    </Select>
  );
}
export function Field({
  label,
  hint,
  ...props
}: React.ComponentProps<typeof Input> & { label: string; hint?: string }) {
  return (
    <label className="field">
      <span>{label}</span>
      <Input {...props} className={`demo-input ${props.className ?? ''}`} />
      {hint && <small>{hint}</small>}
    </label>
  );
}
export function Tick({
  checked,
  onChange,
  children,
}: {
  checked: boolean;
  onChange: (v: boolean) => void;
  children: React.ReactNode;
}) {
  return (
    <label className="tick">
      <Checkbox checked={checked} onCheckedChange={onChange} />
      <span>{children}</span>
    </label>
  );
}
export function Badge({ value }: { value: string }) {
  const green = [
    'CONFIRMED',
    'COMPLETED',
    'EXECUTED',
    'APPROVED',
    'ACTIVE',
    'ENABLED',
    'AVAILABLE',
    'HEALTHY',
    'FINAL',
    'POSTED',
    'GRANTED',
    'ALLOWED',
  ];
  const red = [
    'HIGH',
    'EXPIRED',
    'CANCELLED',
    'HOLD_FAILED',
    'DISABLED',
    'EXCISED',
    'PAYMENT_NOT_FOUND',
    'REJECTED',
  ];
  const orange = [
    'FROZEN_FOR_REVIEW',
    'RECOVERY_PENDING',
    'PENDING',
    'PAYMENT_SUBMITTED',
    'OUTSTANDING',
    'IN_REVIEW',
    'CLOSING',
    'MAINTENANCE',
  ];
  return (
    <span
      className={`status ${green.includes(value) ? 'green' : red.includes(value) ? 'red' : orange.includes(value) ? 'amber' : 'neutral'}`}
    >
      <i />
      {title(value)}
    </span>
  );
}
export function Panel({
  children,
  title: heading,
  action,
  className = '',
}: {
  children: React.ReactNode;
  title?: string;
  action?: React.ReactNode;
  className?: string;
}) {
  return (
    <section className={`panel ${className}`}>
      {heading && (
        <div className="panel-heading">
          <h2>{heading}</h2>
          {action}
        </div>
      )}
      {children}
    </section>
  );
}
export function Empty({
  title: heading = 'No results found',
  text = 'Try another filter or search term.',
  children,
}: {
  title?: string;
  text?: string;
  children?: React.ReactNode;
}) {
  return (
    <div className="empty">
      <Inbox />
      <h3>{heading}</h3>
      <p>{text}</p>
      {children}
    </div>
  );
}
export function DataTable({
  heads,
  rows,
}: {
  heads: string[];
  rows: React.ReactNode[][];
}) {
  return rows.length ? (
    <Table className="data-table">
      <TableHeader>
        <TableRow>
          {heads.map((h, i) => (
            <TableHead key={`${h}-${i}`}>{h}</TableHead>
          ))}
        </TableRow>
      </TableHeader>
      <TableBody>
        {rows.map((r, i) => (
          <TableRow key={i}>
            {r.map((c, j) => (
              <TableCell key={j}>{c}</TableCell>
            ))}
          </TableRow>
        ))}
      </TableBody>
    </Table>
  ) : (
    <Empty />
  );
}
export function SearchBox({
  value,
  onChange,
  placeholder = 'Search references, names…',
}: {
  value: string;
  onChange: (s: string) => void;
  placeholder?: string;
}) {
  return (
    <div className="search-box">
      <Search size={17} />
      <input
        aria-label={placeholder}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={placeholder}
      />
    </div>
  );
}
export function CopyValue({ value }: { value: string }) {
  const { notice } = useDemo();
  return (
    <button
      className="copy-value"
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(value);
          notice('Copied to clipboard');
        } catch {
          notice(`Copy this value: ${value}`);
        }
      }}
    >
      {value}
      <Copy size={14} />
    </button>
  );
}
export function Avatar({
  name,
  small = false,
}: {
  name: string;
  small?: boolean;
}) {
  return (
    <span className={`avatar ${small ? 'small' : ''}`}>
      {name
        .split(' ')
        .map((x) => x[0])
        .slice(0, 2)
        .join('')}
    </span>
  );
}
export function Stat({
  label,
  value,
  note,
  icon: Icon,
  tone = 'green',
}: {
  label: string;
  value: string;
  note: string;
  icon: React.ElementType;
  tone?: string;
}) {
  return (
    <div className="stat">
      <div className="stat-top">
        <span>{label}</span>
        <span className={`stat-icon ${tone}`}>
          <Icon size={18} />
        </span>
      </div>
      <strong>{value}</strong>
      <small>{note}</small>
    </div>
  );
}
export function download(name: string, rows: (string | number)[][]) {
  const csv = rows
    .map((r) =>
      r.map((v) => '"' + String(v).replaceAll('"', '""') + '"').join(','),
    )
    .join('\r\n');
  const blob = new Blob(['\uFEFF' + csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
export function ArrowLink({
  children,
  onClick,
}: {
  children: React.ReactNode;
  onClick: () => void;
}) {
  return (
    <button className="text-link" onClick={onClick}>
      {children}
      <ArrowUpRight size={15} />
    </button>
  );
}
