# Droste Effect MCP Server

A visual vocabulary MCP server for recursive self-reference composition — the Droste effect decomposed into deterministic taxonomic axes for image generation prompt enhancement.

Named after the Dutch Droste cocoa brand whose packaging depicted a nurse holding a tray with a box of Droste cocoa, which itself showed the nurse holding the tray, infinitely nested.

## Architecture

Three-layer olog pattern following the standard cost-optimization architecture:

| Layer | Function | Cost |
|-------|----------|------|
| **Layer 1** | Deterministic taxonomy lookup and enum validation | Zero |
| **Layer 2** | Compositional mapping via olog morphisms (geometric specs, mutation vectors, termination specs) | Zero |
| **Layer 3** | Tool interface exposing parameters for LLM creative synthesis | Single LLM call |

## Taxonomic Axes

Seven independent compositional dimensions, each finite and enumerable:

**Recursion Depth** — How many levels of self-reference are visible: `single`, `double`, `triple`, `infinite`, `broken`

**Scale Ratio** — Proportional relationship between parent and nested frame: `golden` (0.618), `dramatic` (0.3), `subtle` (0.8), `irregular`, `expanding` (1.3, inverted)

**Portal Geometry** — Shape and type of the frame-within-frame boundary: `mirror`, `screen`, `package`, `window`, `photograph`, `painting`, `liquid`, `circular`, `irregular`, `anamorphic`

**Portal Placement** — Where the recursive frame sits in the composition: `center`, `thirds`, `held`, `environmental`, `peripheral`, `overlapping`

**Content Mutation** — How content transforms between recursion levels: `exact`, `temporal`, `chromatic`, `stylistic`, `narrative`, `degraded`, `enhanced`, `perspective`, `none_break`

**Termination Strategy** — How the deepest recursion level resolves: `vanish`, `blur`, `black`, `reveal`, `mirror_break`, `loop`, `emergence`, `text`

**Advertising Intent** — Rhetorical function in commercial context: `infinite_quality`, `self_perpetuating`, `unboxing`, `meta_awareness`, `heritage`, `craft`, `viral`, `none`

## Tools

### `get_droste_visual_types`
Lists all taxonomy axes with enumerated values. Entry point for parameter discovery.

### `get_portal_geometry_specs`
Returns explicit geometric specifications for a portal type: boundary shape, light behavior, edge treatment, and depth cues. Zero-cost deterministic lookup.

### `get_mutation_vector`
Returns the per-level transformation delta for a content mutation type, including accumulation behavior and concrete examples.

### `map_droste_parameters`
Primary compositional mapping tool. Combines all taxonomy selections into a unified parameter set with geometric specifications, mutation vectors, and structural metadata. Output feeds directly into LLM synthesis.

Structural tension indicators are reported neutrally — they describe the configuration, not prescribe visual success or failure.

### `generate_droste_prompt`
Generates image-generation-ready prompt components from a complete parameter set. Uses explicit geometric specifications:
- Precise angles and positions for portal placement
- Specific scale ratios between recursion levels
- Material and light specifications for portal boundaries
- Exact mutation deltas per recursion level

Components are returned as structured data for final assembly via LLM creative synthesis.

### `search_droste_patterns`
Maps natural language descriptions to taxonomy selections via keyword extraction. Examples:
- "product packaging that shows itself" → `package` portal, `exact` mutation, `infinite` depth
- "phone screen showing the same scene" → `screen` portal, `exact` mutation
- "painting within a painting aging over time" → `painting` portal, `temporal` mutation
- "coffee cup reflection" → `liquid` portal, `chromatic` mutation

### `get_droste_composition_analysis`
Returns categorical properties of a configuration: fixed-point classification (true/approximate/transformative), self-similarity metric, gaze vector dynamics, and compositional weight distribution. Maps to endofunctor classification.

## Category Theory Notes

The Droste effect is an endofunctor — the image maps to itself — and nesting levels are iterated applications. Key structural properties:

- **Exact mutation** produces a true fixed-point: the image is invariant under the recursion functor
- **Accumulating mutations** (temporal, chromatic, stylistic) produce contractive mappings that converge toward a limit
- **Breaking mutations** (none_break) produce transformative mappings where the functor's fixed-point is deliberately violated
- **Loop termination** creates a Möbius-like structure where the innermost frame maps back to the outermost — a true categorical fixed-point

The seven axes compose functorially: any valid selection from each axis produces a valid Droste configuration.

## Deployment

### FastMCP Cloud

Entry point returns the server object:

```
droste_effect_mcp_sketch.py:mcp
```

The `create_server()` function returns the `mcp` object. Cloud handles the event loop.

### Local

```bash
python droste_effect_mcp_sketch.py
```

## Integration

Standard prompt enhancer pattern:

```
Claude → intent JSON → MCP taxonomy mapping → deterministic enhancement → single LLM synthesis call
```

The MCP server handles steps 2-3 (zero-cost). Claude handles intent extraction (step 1) and creative synthesis (step 4).
