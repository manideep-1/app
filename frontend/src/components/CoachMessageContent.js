import React, { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { oneDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import { Copy, Check } from 'lucide-react';

const CODE_BLOCK_REGEX = /```(\w*)\n?([\s\S]*?)```/g;

function CodeBlock({ language, code }) {
  const [copied, setCopied] = useState(false);
  const lang = (language || 'text').toLowerCase();
  const codeStr = typeof code === 'string' ? code : String(code ?? '');

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(codeStr);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (_) {}
  };

  return (
    <div className="relative group my-2 rounded-lg overflow-hidden border border-border/60 bg-[#1e1e1e]">
      <div className="flex items-center justify-between px-3 py-1.5 border-b border-border/60 bg-[#252526]">
        <span className="text-xs text-muted-foreground font-mono">{lang || 'plaintext'}</span>
        <button
          type="button"
          onClick={handleCopy}
          className="p-1.5 rounded hover:bg-white/10 text-muted-foreground hover:text-foreground transition-colors"
          aria-label="Copy code"
        >
          {copied ? <Check className="w-3.5 h-3.5 text-green-500" /> : <Copy className="w-3.5 h-3.5" />}
        </button>
      </div>
      <SyntaxHighlighter
        language={lang}
        style={oneDark}
        customStyle={{ margin: 0, padding: '12px 16px', fontSize: '13px', background: 'transparent' }}
        codeTagProps={{ style: { fontFamily: 'var(--font-mono), monospace' } }}
        showLineNumbers={false}
        PreTag="div"
      >
        {codeStr.trim()}
      </SyntaxHighlighter>
    </div>
  );
}

function parseContent(text) {
  const str = text == null ? '' : typeof text === 'string' ? text : String(text);
  if (!str) return [{ type: 'text', value: '' }];
  const parts = [];
  let lastIndex = 0;
  let match;
  const re = new RegExp(CODE_BLOCK_REGEX.source, 'g');
  while ((match = re.exec(str)) !== null) {
    if (match.index > lastIndex) {
      parts.push({ type: 'text', value: str.slice(lastIndex, match.index) });
    }
    parts.push({ type: 'code', language: match[1] || '', value: match[2] });
    lastIndex = match.index + match[0].length;
  }
  if (lastIndex < str.length) {
    parts.push({ type: 'text', value: str.slice(lastIndex) });
  }
  if (parts.length === 0) parts.push({ type: 'text', value: str });
  return parts;
}

function escapeRegExp(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** Split a line so that catalog problem titles become links to the problem page. */
function linkifyLine(line, linkRegex, idByTitle, keyPrefix) {
  if (!linkRegex || !line) return line;
  const out = [];
  let last = 0;
  let m;
  const re = new RegExp(linkRegex.source, 'g');
  while ((m = re.exec(line)) !== null) {
    if (m.index > last) out.push(line.slice(last, m.index));
    out.push(
      <Link
        key={`${keyPrefix}-${m.index}`}
        to={`/problems/${idByTitle[m[0]]}`}
        className="text-primary underline underline-offset-2 hover:opacity-80"
      >
        {m[0]}
      </Link>
    );
    last = m.index + m[0].length;
  }
  if (out.length === 0) return line;
  if (last < line.length) out.push(line.slice(last));
  return out;
}

export default function CoachMessageContent({ content, links }) {
  const parts = parseContent(content);
  const { linkRegex, idByTitle } = useMemo(() => {
    const list = Array.isArray(links) ? links.filter((l) => l && l.title && l.problemId) : [];
    if (list.length === 0) return { linkRegex: null, idByTitle: {} };
    const ids = {};
    list.forEach((l) => {
      ids[l.title] = l.problemId;
    });
    const titles = Object.keys(ids).sort((a, b) => b.length - a.length).map(escapeRegExp);
    return { linkRegex: new RegExp(`(?<![\\w])(?:${titles.join('|')})(?![\\w])`), idByTitle: ids };
  }, [links]);
  return (
    <div className="whitespace-pre-wrap break-words text-sm leading-relaxed">
      {parts.map((part, i) => {
        if (part.type === 'text') {
          const value = part.value || '';
          return (
            <span key={i} className="inline">
              {value.split('\n').map((line, j) => (
                <React.Fragment key={j}>
                  {j > 0 && <br />}
                  {linkifyLine(line, linkRegex, idByTitle, `${i}-${j}`)}
                </React.Fragment>
              ))}
            </span>
          );
        }
        return <CodeBlock key={i} language={part.language} code={part.value} />;
      })}
    </div>
  );
}
