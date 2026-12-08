# Interface verification scope

Actual Chrome inspection covered a 1200×900 desktop and 390×844 phone, the opening, boundary comparison, scoring replay, four schedules, chunk stepping, finite playback and pause, less/equal/more/original-unsupported filters, empty search and reset, invalid N and recovery, case navigation, expanded evidence, and exports. Phone document width was 390 pixels. The document audit has its own labeled horizontal scroll region.

Case 125's native JSON download matched every original byte. Its balanced final CSV contained five document rows and nine fields, all checked against the saved input and selections. A native boundary JSON export was also downloaded for N=5, chunks=4 and compared with that saved configuration.

A private local QA server caused first-request HTTP 503 responses for cases 125, 126 and 127, an invalid case structure and a failed index fetch. Each failure appeared in the app, and the explicit retry restored its saved evidence. This server and its injected accessibility controls are excluded from the release.

Initial UI failures are retained privately: malformed less/equal option tags, a complementary landmark nested in main, and lost focus after rebuilding chunk controls. The markup and landmark were corrected; controls now restore focus after rendering. A focused Previous chunk retained its ID and a visible three-pixel outline. Two label-targeted automation attempts could not resolve a dynamically rebuilt select; direct inspection and the visible control subsequently verified its behavior. These attempts are not counted as successful tests.

Final axe checks reported zero violations and zero incomplete checks on desktop boundary and replay states and phone expanded-boundary evidence. Phone replay reported zero violations with ten incomplete contrast checks for partially obscured or short table text. Calculated contrast for the actual palette is recorded separately; this does not turn an incomplete automated result into a complete manual audit.

UI critique: the opening carries the denominator and device limitation; the table retains reversed spans even though the rail shows only positive spans; synthetic scores and operation units are labeled at the point of use. Filters were repaired after inspection. Method and evidence hierarchy, phone width and focus recovery were rechecked. No paper art, external font or decorative animation is used. Playback is opt-in, finite and pausable. CSS includes reduced-motion support; OS reduced-motion emulation was not performed.

A spoken screen-reader audit, full keyboard traversal and verified 200% browser zoom remain unrun. Keyboard range stepping and visible focus were checked, not every possible keyboard path. Performance service responses and hosted release checks are retained separately; quota errors are unavailable measurements, not scores. Fresh hosted interactions and exact Linux/artifact comparisons are reported only after observed completion.
