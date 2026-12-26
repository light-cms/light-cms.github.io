/**
 * Restore canonical, hreflang, and social metadata tags after the Parcel HTML
 * build.
 *
 * Parcel resolves absolute URLs into hashed asset names, which corrupts
 * `<link rel="canonical">`, `<link rel="alternate" hreflang="...">`, and
 * `<meta property="og:image">` / `<meta name="twitter:image">` (especially for
 * external post images). This script copies those tags verbatim from a
 * pre-Parcel snapshot of the built site.
 *
 * Usage: bun scripts/restore-head-links.ts <snapshot-dir> <output-dir>
 */
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join, relative } from "node:path";

const [snapshotDir, outputDir] = process.argv.slice(2);
if (!snapshotDir || !outputDir) {
	console.error(
		"usage: bun scripts/restore-head-links.ts <snapshot-dir> <output-dir>",
	);
	process.exit(1);
}

// Matches canonical/hreflang links and OpenGraph/Twitter/article meta tags in
// both Zola (quoted) and Parcel (unquoted) output.
const headLink =
	/<link[^>]*(?:rel="?canonical"?|hreflang=)[^>]*>|<meta[^>]*(?:property="?(?:og:|article:)[^">\s]*"?|name="?twitter:[^">\s]*"?)[^>]*>/g;

function htmlFiles(dir: string): string[] {
	const found: string[] = [];
	for (const entry of readdirSync(dir, { withFileTypes: true })) {
		const full = join(dir, entry.name);
		if (entry.isDirectory()) {
			found.push(...htmlFiles(full));
		} else if (entry.name.endsWith(".html")) {
			found.push(full);
		}
	}
	return found;
}

let patched = 0;
for (const outputPath of htmlFiles(outputDir)) {
	const relPath = relative(outputDir, outputPath);
	const snapshotPath = join(snapshotDir, relPath);
	// Files generated after the snapshot (e.g. by Pagefind) have no original.
	if (!existsSync(snapshotPath)) continue;
	const snapshot = readFileSync(snapshotPath, "utf8");
	const output = readFileSync(outputPath, "utf8");

	const originalLinks = [...snapshot.matchAll(headLink)].map(
		(match) => match[0],
	);
	if (originalLinks.length === 0) continue;

	let index = 0;
	const restored = output.replace(headLink, () => {
		const link = originalLinks[index];
		index += 1;
		return link ?? "";
	});

	if (index !== originalLinks.length) {
		console.error(
			`${relPath}: expected ${originalLinks.length} head links, found ${index} after Parcel`,
		);
		process.exit(1);
	}

	if (restored !== output) {
		writeFileSync(outputPath, restored);
		patched += 1;
	}
}

console.log(`Restored canonical/hreflang/social tags in ${patched} files`);
