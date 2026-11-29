import { useEffect, useEffectEvent, useId, type RefObject } from "react";
import { Stage } from "./Stage";
import type { LuckyDrawDetail, Prize } from "./types";
import type { Spin } from "./useSpin";
import { PrizeHeading, WinRow, winsByPrize } from "./WinRow";

/**
 * "Trình chiếu" (US7): the stage over the whole window for a TV or a projector. A view of the
 * program's page (`?xem=trinh-chieu`), in the same tab: the shell hides its sidebar and bars
 * (useBareShell) and this fills the window (EM 2026-11-29: "ra 1 page to trong page của chúng ta").
 * Neither a dialog over the page nor the Fullscreen API: on the EM's MacBook, Safari painted the
 * fullscreen page over the presentation's dialog. The browser's own full screen (F11) stays the
 * room's choice. Esc, "Thoát trình chiếu" or the browser's Back leaves it; not while the wheel
 * turns.
 */
export function Presentation({
  draw,
  prize,
  spin,
  buttonRef,
  onPick,
  onClose,
}: {
  draw: LuckyDrawDetail;
  prize: Prize | null;
  spin: Spin;
  buttonRef: RefObject<HTMLButtonElement | null>;
  onPick: (prizeId: string) => void;
  onClose: () => void;
}) {
  const titleId = useId();
  const leave = useEffectEvent(onClose);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      // A popup over it (the winner, a sheet, the command palette) takes Esc for itself.
      if (e.key === "Escape" && !e.defaultPrevented && !document.querySelector("dialog[open]")) leave();
    };
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("keydown", onKey);
    };
  }, []);

  return (
    <section className="ld-present chrome" aria-labelledby={titleId}>
      <div className="ld-present-head">
        <h1 id={titleId} className="ld-present-title">
          {draw.name}
        </h1>
        <button type="button" className="btn btn-secondary" aria-disabled={spin.busy || undefined} onClick={onClose}>
          Thoát trình chiếu
        </button>
      </div>
      <Stage draw={draw} prize={prize} spin={spin} pick={onPick} buttonRef={buttonRef}>
        <PresentationWins draw={draw} fresh={spin.shownId} />
      </Stage>
    </section>
  );
}

/**
 * The winners beside the wheel on the screen the room watches: a fixed panel that scrolls inside
 * (EM 2026-11-28), grouped by prize like the page's list, without the row menus.
 */
function PresentationWins({ draw, fresh }: { draw: LuckyDrawDetail; fresh: string | null }) {
  const id = useId();
  const groups = winsByPrize(draw);
  return (
    <section className="ld-present-wins" aria-labelledby={`${id}-title`}>
      <h2 id={`${id}-title`} className="ld-present-wins-title">
        Danh sách trúng thưởng
      </h2>
      <div className="ld-scroll" role="region" aria-labelledby={`${id}-title`} tabIndex={0}>
        {groups.length === 0 ? (
          <p className="empty-note">Chưa có ai trúng.</p>
        ) : (
          <div className="ld-groups">
            {groups.map(({ prize, wins }) => (
              <section key={prize.id} className="ld-group" aria-label={prize.name}>
                <PrizeHeading prize={prize} level={3} />
                <ul className="ld-wins">
                  {wins.map((w) => (
                    <WinRow key={w.result.id} win={w} fresh={w.result.id === fresh} />
                  ))}
                </ul>
              </section>
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
