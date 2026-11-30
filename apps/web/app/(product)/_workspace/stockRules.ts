// The Stock tab's rules, kept apart from the screen so they can be tested.

/** Low: counted in stock, some left, and at or below the item's own low-stock number, else the
 *  shop's (the same rule as the list's filter and the owner's alerts). A daily limit is an
 *  allowance, never "low". */
export function isLow(system: number, daily: boolean, own: number | null | undefined, shop: number): boolean {
  return !daily && system > 0 && system <= (own ?? shop);
}

/** Every item of a list the API hands out in pages. Stops at the total, or at an empty page if
 *  the list shrank meanwhile. The first page's other fields are the answer's. */
export async function allPages<T, P extends { items: T[]; total: number }>(
  read: (offset: number, limit: number) => Promise<P>, limit: number,
): Promise<P> {
  const first = await read(0, limit);
  const items = [...first.items];
  let total = first.total;
  while (items.length < total) {
    const page = await read(items.length, limit);
    if (page.items.length === 0) break;
    items.push(...page.items);
    total = page.total;
  }
  return { ...first, items };
}
