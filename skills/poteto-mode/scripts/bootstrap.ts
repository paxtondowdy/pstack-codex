import { existsSync } from "node:fs";
import { join } from "node:path";

export function ensureDependenciesInstalled(): void {
  const packagePath = join(import.meta.dir, "node_modules", "commander", "package.json");
  if (!existsSync(packagePath)) {
    throw new Error(
      "Missing local dependencies. Review package.json and bun.lock, then explicitly run bun install --frozen-lockfile in this scripts directory. No dependencies were installed automatically."
    );
  }
}
