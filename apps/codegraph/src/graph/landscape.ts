/** The layered map (CODEGRAPH_LLD.md section 4.10). `source` is a URL from the section 2 table. */

export type LayerId = 'format' | 'indexer' | 'storage' | 'serving' | 'org';
/**
 * spec = published openly; project = open-source project; licensed = the queries and libraries are open
 * source but the engine is licensed separately (CodeQL); standard = published by a standards body (SPDX as
 * ISO/IEC 5962:2021, CycloneDX as ECMA-424); pattern = each organization assembles it itself.
 */
export type PieceStatus = 'spec' | 'project' | 'licensed' | 'standard' | 'pattern';
export interface Piece {
  id: string;
  layer: LayerId;
  name: string;
  status: PieceStatus;
  source: string | null;
}

export const LAYERS: LayerId[] = ['format', 'indexer', 'storage', 'serving', 'org'];

const LSIF_OVERVIEW = 'https://raw.githubusercontent.com/microsoft/language-server-protocol/gh-pages/_overviews/lsif/overview.md';
const LSP_SPEC = 'https://raw.githubusercontent.com/microsoft/language-server-protocol/gh-pages/_specifications/lsp/3.17/specification.md';
const SCIP = 'https://github.com/scip-code/scip';
const KYTHE = 'https://raw.githubusercontent.com/kythe/kythe/master/kythe/docs/kythe-overview.txt';
const MCP = 'https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2026-07-28/architecture/index.mdx';
const BACKSTAGE = 'https://raw.githubusercontent.com/backstage/backstage/master/docs/features/software-catalog/system-model.md';

export const PIECES: Piece[] = [
  { id: 'lsif', layer: 'format', name: 'LSIF', status: 'spec', source: LSIF_OVERVIEW },
  { id: 'scip', layer: 'format', name: 'SCIP', status: 'spec', source: SCIP },
  { id: 'kythe-schema', layer: 'format', name: 'Kythe graph schema', status: 'spec', source: KYTHE },
  { id: 'tree-sitter', layer: 'indexer', name: 'tree-sitter', status: 'project', source: 'https://github.com/tree-sitter/tree-sitter' },
  { id: 'scip-indexers', layer: 'indexer', name: 'SCIP indexers (one per language)', status: 'project', source: SCIP },
  { id: 'kythe-indexers', layer: 'indexer', name: 'Kythe indexers', status: 'project', source: KYTHE },
  { id: 'codeql', layer: 'indexer', name: 'CodeQL extractors and databases', status: 'licensed', source: 'https://raw.githubusercontent.com/github/codeql/main/docs/codeql/codeql-overview/about-codeql.rst' },
  { id: 'glean', layer: 'storage', name: 'Glean', status: 'project', source: 'https://raw.githubusercontent.com/facebookincubator/Glean/main/README.md' },
  { id: 'central-index', layer: 'storage', name: 'One central index', status: 'pattern', source: 'https://abseil.io/resources/swe-book/html/ch17.html' },
  { id: 'registry', layer: 'storage', name: 'Registry of snapshots, by repo and commit', status: 'pattern', source: null },
  { id: 'mcp', layer: 'serving', name: 'Model Context Protocol (MCP)', status: 'spec', source: MCP },
  { id: 'lsp', layer: 'serving', name: 'Language Server Protocol (LSP)', status: 'spec', source: LSP_SPEC },
  { id: 'graph-tools', layer: 'serving', name: 'Which tools a graph server offers', status: 'pattern', source: null },
  { id: 'backstage', layer: 'org', name: 'Backstage software catalog', status: 'project', source: BACKSTAGE },
  { id: 'openapi', layer: 'org', name: 'OpenAPI', status: 'spec', source: 'https://raw.githubusercontent.com/OAI/OpenAPI-Specification/main/versions/3.2.1.md' },
  { id: 'asyncapi', layer: 'org', name: 'AsyncAPI', status: 'spec', source: 'https://raw.githubusercontent.com/asyncapi/spec/master/spec/asyncapi.md' },
  { id: 'protobuf', layer: 'org', name: 'Protocol Buffers', status: 'spec', source: 'https://raw.githubusercontent.com/protocolbuffers/protobuf/main/README.md' },
  { id: 'graphql', layer: 'org', name: 'GraphQL', status: 'spec', source: 'https://raw.githubusercontent.com/graphql/graphql-spec/main/README.md' },
  { id: 'spdx', layer: 'org', name: 'SPDX', status: 'standard', source: 'https://raw.githubusercontent.com/spdx/spdx-spec/develop/submissions/OMG/annexes/omg-history.md' },
  { id: 'cyclonedx', layer: 'org', name: 'CycloneDX', status: 'standard', source: 'https://raw.githubusercontent.com/CycloneDX/specification/master/README.md' },
  { id: 'joining', layer: 'org', name: 'Joining code, contracts and ownership into one graph', status: 'pattern', source: null },
];

export function piecesIn(layer: LayerId): Piece[] {
  return PIECES.filter((p) => p.layer === layer);
}

export function countByStatus(layer: LayerId): Record<PieceStatus, number> {
  const r: Record<PieceStatus, number> = { spec: 0, project: 0, licensed: 0, standard: 0, pattern: 0 };
  for (const p of piecesIn(layer)) r[p.status] += 1;
  return r;
}
