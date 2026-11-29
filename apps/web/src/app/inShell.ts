import { createContext, useContext, useLayoutEffect } from "react";

/**
 * True below the shell's `<main>`: a status page rendered there is a section, not a second
 * `<main id="main">` (one main landmark per page). Its own module so the lazy StatusPage chunk
 * stays out of the startup bundle.
 */
export const InShell = createContext(false);

/** The shell's switch for its sidebar, top bar and tab bar (`useBareShell`). */
export const ShellBare = createContext<(bare: boolean) => void>(() => undefined);

/**
 * A screen that takes the whole window inside the app, in the same tab (the lucky draw's
 * presentation, EM 2026-11-29): while `bare` is true the shell hides its sidebar, top bar and tab
 * bar and drops its gutters. The screen stays mounted, so its state carries over both ways.
 */
export function useBareShell(bare: boolean) {
  const setBare = useContext(ShellBare);
  // Before paint: the bars never flash over a screen that opens bare.
  useLayoutEffect(() => {
    setBare(bare);
    return () => {
      setBare(false);
    };
  }, [bare, setBare]);
}
