// Plain shapes the shared components accept. The apps keep their Zod schemas; their inferred
// types must be assignable to these (tsc checks that at each call site).
export type Locale = 'en' | 'he';

export interface LocalizedText {
  en: string;
  he?: string;
}

export interface BenchMcqQuestion {
  type: 'mcq';
  id: string;
  prompt: LocalizedText;
  choices: LocalizedText[];
  correctIndex: number;
  explanation: LocalizedText;
}

export interface BenchNumericQuestion {
  type: 'numeric';
  id: string;
  prompt: LocalizedText;
  correctValue: number;
  tolerance: number;
  explanation: LocalizedText;
}

export type BenchQuestion = BenchMcqQuestion | BenchNumericQuestion;
