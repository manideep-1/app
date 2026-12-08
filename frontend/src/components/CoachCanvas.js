import React, { useCallback, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import api from '@/utils/api';
import { Progress } from '@/components/ui/progress';
import { Checkbox } from '@/components/ui/checkbox';
import { CalendarDays, CheckCircle2, ChevronDown, ChevronRight, ExternalLink, Library, Loader2 } from 'lucide-react';
import { DIFFICULTY_COLORS } from '@/utils/constants';

const DIFF_DOT = {
  easy: 'bg-green-400',
  medium: 'bg-yellow-400',
  hard: 'bg-red-400',
};

function DifficultyTag({ difficulty }) {
  const d = difficulty || 'medium';
  return (
    <span className={`shrink-0 text-[10px] font-medium uppercase tracking-wide ${DIFFICULTY_COLORS[d] || 'text-muted-foreground'}`}>
      {d}
    </span>
  );
}

function ProblemLink({ problem, solved }) {
  const d = problem.difficulty || 'medium';
  return (
    <Link
      to={`/problems/${problem.problemId}`}
      className="group flex items-center gap-2 min-w-0 flex-1 hover:text-primary transition-colors"
      title={`Open ${problem.title}`}
    >
      <span className={`w-1.5 h-1.5 rounded-full shrink-0 ${DIFF_DOT[d] || 'bg-muted-foreground'}`} />
      <span className={`truncate ${solved ? 'line-through text-muted-foreground' : ''}`}>{problem.title}</span>
      <ExternalLink className="w-3 h-3 shrink-0 opacity-0 group-hover:opacity-60" />
    </Link>
  );
}

/** Every other catalog problem that serves the goal, grouped by topic (easy -> hard). */
const PREVIEW_COUNT = 12;

export function ProblemGroups({ groups, initiallyOpen = 1, emptyText = 'No problems found.' }) {
  const [open, setOpen] = useState(() => new Set((groups || []).slice(0, initiallyOpen).map((g) => g.topic)));
  const [expanded, setExpanded] = useState(() => new Set());
  const toggle = (topic) =>
    setOpen((prev) => {
      const next = new Set(prev);
      if (next.has(topic)) next.delete(topic);
      else next.add(topic);
      return next;
    });
  if (!groups || groups.length === 0) return <p className="text-xs text-muted-foreground">{emptyText}</p>;
  return (
    <div className="space-y-2">
      {groups.map((g) => {
        const isOpen = open.has(g.topic);
        const solved = g.problems.filter((p) => p.solved).length;
        return (
          <div key={g.topic} className="rounded-lg border border-border/50 bg-background/40">
            <button
              type="button"
              onClick={() => toggle(g.topic)}
              className="w-full flex items-center justify-between gap-2 px-3 py-2 text-sm font-medium hover:bg-muted/40 rounded-lg"
              aria-expanded={isOpen}
            >
              <span className="flex items-center gap-2">
                {isOpen ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
                {g.topic}
              </span>
              <span className="text-xs text-muted-foreground">
                {solved > 0 ? `${solved}/` : ''}{g.problems.length}{g.count > g.problems.length ? ` of ${g.count}` : ''} problems
              </span>
            </button>
            {isOpen && (
              <ul className="grid gap-x-4 gap-y-1 px-3 pb-3 sm:grid-cols-2">
                {(expanded.has(g.topic) ? g.problems : g.problems.slice(0, PREVIEW_COUNT)).map((p) => (
                  <li key={p.problemId} className="flex items-center gap-2 text-sm min-w-0">
                    {p.solved && <CheckCircle2 className="w-3.5 h-3.5 text-green-400 shrink-0" aria-label="Solved" />}
                    <ProblemLink problem={p} solved={p.solved} />
                    <DifficultyTag difficulty={p.difficulty} />
                  </li>
                ))}
                {g.problems.length > PREVIEW_COUNT && (
                  <li className="sm:col-span-2 pt-1">
                    <button
                      type="button"
                      onClick={() =>
                        setExpanded((prev) => {
                          const next = new Set(prev);
                          if (next.has(g.topic)) next.delete(g.topic);
                          else next.add(g.topic);
                          return next;
                        })
                      }
                      className="text-xs text-primary hover:underline"
                    >
                      {expanded.has(g.topic)
                        ? 'Show fewer'
                        : `Show all ${g.problems.length} (${['easy', 'medium', 'hard']
                            .map((d) => `${g.problems.filter((p) => p.difficulty === d).length} ${d}`)
                            .join(', ')})`}
                    </button>
                  </li>
                )}
              </ul>
            )}
          </div>
        );
      })}
    </div>
  );
}

/** Practice bank for the active plan (all remaining problems for the goal). */
export function PracticeBank({ refreshKey }) {
  const [bank, setBank] = useState(null);
  const [loading, setLoading] = useState(true);
  useEffect(() => {
    let alive = true;
    setLoading(true);
    api
      .get('coach/my-plan/bank')
      .then(({ data }) => alive && setBank(data?.bank || null))
      .catch(() => alive && setBank(null))
      .finally(() => alive && setLoading(false));
    return () => {
      alive = false;
    };
  }, [refreshKey]);
  if (loading) {
    return (
      <div className="flex items-center gap-2 text-xs text-muted-foreground">
        <Loader2 className="w-3.5 h-3.5 animate-spin" /> Loading practice bank...
      </div>
    );
  }
  if (!bank) return null;
  return (
    <div className="space-y-2">
      <div className="flex items-center gap-2 text-sm font-semibold">
        <Library className="w-4 h-4 text-primary" />
        Practice bank: {bank.totalProblems} more problems
        {bank.targetCompany && bank.targetCompany !== 'Generic' ? ` asked at ${bank.targetCompany}` : ''}
      </div>
      <p className="text-xs text-muted-foreground">
        Everything else in the catalog that fits this goal, grouped by topic and ordered easy to hard. Use it when you finish a day early or want more reps on a topic.
      </p>
      <ProblemGroups groups={bank.groups} initiallyOpen={0} />
    </div>
  );
}

/** Day-by-day board of the active plan, with every problem linked. */
export function PlanBoard({ plan, onToggle, updatingId }) {
  return (
    <div className="flex gap-3 overflow-x-auto pb-2 snap-x">
      {(plan.days || []).map((day) => (
        <div
          key={day.planDayId}
          className={`snap-start shrink-0 w-64 rounded-lg border bg-background/50 p-3 space-y-2 ${
            day.isMockInterviewDay ? 'border-primary/50' : day.isMissed ? 'border-amber-500/40' : 'border-border/50'
          }`}
        >
          <div className="flex items-baseline justify-between gap-2">
            <span className="text-xs font-semibold text-muted-foreground">Day {day.day}</span>
            <span className="text-[10px] text-muted-foreground">
              {day.completedProblems}/{day.totalProblems}
            </span>
          </div>
          <div className="text-sm font-medium leading-tight">{day.focusTopic}</div>
          <Progress value={day.completionPercent} className="h-1" />
          <ul className="space-y-1.5">
            {(day.problems || []).map((p) => {
              const done = p.status === 'completed';
              return (
                <li key={p.planProblemId} className="flex items-center gap-2 text-sm min-w-0">
                  <Checkbox
                    checked={done}
                    disabled={!onToggle || updatingId === p.planProblemId}
                    onCheckedChange={(v) => onToggle && onToggle(p.planProblemId, v ? 'completed' : 'not_started')}
                    aria-label={`Mark ${p.title} done`}
                  />
                  <ProblemLink problem={p} solved={done} />
                </li>
              );
            })}
          </ul>
        </div>
      ))}
    </div>
  );
}

/** Canvas shown inside a coach chat reply for a prep plan. */
function PlanCanvas({ planId }) {
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(true);
  const [updatingId, setUpdatingId] = useState(null);
  const [refreshKey, setRefreshKey] = useState(0);

  const load = useCallback(async () => {
    try {
      const { data } = await api.get('coach/my-plan');
      setPlan(data?.plan || null);
    } catch (_) {
      setPlan(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load, planId]);

  const toggle = async (planProblemId, status) => {
    setUpdatingId(planProblemId);
    try {
      const { data } = await api.patch(`coach/my-plan/problems/${planProblemId}`, { status });
      setPlan(data?.plan || null);
      setRefreshKey((k) => k + 1);
    } catch (_) {
      /* keep current state */
    } finally {
      setUpdatingId(null);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center gap-2 text-xs text-muted-foreground py-2">
        <Loader2 className="w-3.5 h-3.5 animate-spin" /> Loading plan...
      </div>
    );
  }
  if (!plan || (planId && plan.planId !== planId)) {
    return (
      <p className="text-xs text-muted-foreground">
        This plan was replaced or deleted. <Link to="/my-plan" className="text-primary hover:underline">Open My Plan</Link> to see your current one.
      </p>
    );
  }
  return (
    <div className="space-y-4" data-testid="coach-plan-canvas">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 font-semibold">
          <CalendarDays className="w-4 h-4 text-primary" />
          {plan.durationDays}-day {plan.targetCompany} plan
        </div>
        <div className="flex items-center gap-3 text-xs text-muted-foreground">
          <span>
            {plan.completedProblems}/{plan.totalProblems} solved ({plan.overallCompletionPercent}%)
          </span>
          <Link to="/my-plan" className="text-primary hover:underline">Open My Plan</Link>
        </div>
      </div>
      <Progress value={plan.overallCompletionPercent} className="h-1.5" />
      <PlanBoard plan={plan} onToggle={toggle} updatingId={updatingId} />
      <PracticeBank refreshKey={refreshKey} />
    </div>
  );
}

function ProblemSetCanvas({ canvas }) {
  return (
    <div className="space-y-2" data-testid="coach-problem-set-canvas">
      <div className="flex items-center gap-2 text-sm font-semibold">
        <Library className="w-4 h-4 text-primary" />
        {canvas.title}
      </div>
      <p className="text-xs text-muted-foreground">Solve them in this order, easy to hard. Each title opens the problem.</p>
      <ProblemGroups groups={canvas.groups} initiallyOpen={canvas.groups?.length || 1} />
    </div>
  );
}

export default function CoachCanvas({ canvas }) {
  if (!canvas || typeof canvas !== 'object') return null;
  let body = null;
  if (canvas.type === 'plan') body = <PlanCanvas planId={canvas.plan_id} />;
  else if (canvas.type === 'problem_set') body = <ProblemSetCanvas canvas={canvas} />;
  if (!body) return null;
  return <div className="mt-3 rounded-xl border border-border/60 bg-card/40 p-3">{body}</div>;
}
