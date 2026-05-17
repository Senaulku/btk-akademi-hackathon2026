type ScoreBoxProps = {
  title: string;
  value: string | number;
};

export function ScoreBox({ title, value }: ScoreBoxProps) {
  return (
    <div className="rounded-2xl bg-white p-5 shadow-sm">
      <p className="text-sm text-slate-500">{title}</p>
      <p className="mt-2 text-3xl font-bold text-slate-900">{value}</p>
    </div>
  );
}