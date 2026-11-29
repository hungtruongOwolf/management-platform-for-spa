/**
 * URL state of /vong-quay/$drawId (lib/searchState.ts): the page or its presentation, the side
 * column's tab, the participants' filter chip and search.
 * The screen parses it itself, so the schema stays in its lazy chunk (no `validateSearch`).
 */
import { param, searchSchema } from "../../lib/searchState";
import type { PeopleFilter } from "./draw";

export const PEOPLE_FILTERS = ["all", "female", "male", "won"] as const satisfies readonly PeopleFilter[];

/** The side column's tabs: prizes (the default), winners, participants. */
export const SIDE_TABS = ["giai", "trung", "nguoi"] as const;
export type SideTab = (typeof SIDE_TABS)[number];

/** The program's page, or its presentation over the whole window (US7, EM 2026-11-29). */
export const VIEWS = ["trang", "trinh-chieu"] as const;
export type View = (typeof VIEWS)[number];

/**
 * ?xem=trinh-chieu&tab=nguoi&loc=female&q=lan — defaults (the page, prizes, everyone, no search)
 * stay out of the URL.
 */
export const drawSearch = searchSchema({
  xem: param.oneOf<View>(VIEWS, "trang"),
  tab: param.oneOf<SideTab>(SIDE_TABS, "giai"),
  loc: param.oneOf<PeopleFilter>(PEOPLE_FILTERS, "all"),
  q: param.text(60),
});
