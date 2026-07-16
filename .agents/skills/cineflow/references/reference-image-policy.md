# Reference image policy

Use only `{{Image N}}` for a single source and `{{Mixed N}}` for a declared composite.

For every reference, record:

- **Controls:** its permitted responsibility, such as identity, face, wardrobe, prop, scene structure, composition, camera, light, color, material, or action.
- **Must not control:** all nearby domains that should remain independent.
- **Priority:** a positive integer; lower number wins.
- **Conflict rule:** preserve the higher-priority source only inside its permitted domain. Never let priority expand scope.

If one image has multiple responsibilities, list them explicitly. If responsibilities cannot be separated, create a declared `{{Mixed N}}` and document its components. Never imply access to an image that was not supplied.
