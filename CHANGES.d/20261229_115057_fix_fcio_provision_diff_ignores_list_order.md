- fix(fcio): `fcio provision --diff` no longer reports changes when only the
  order of `classes` or aliases differs between environment and API. List
  values are compared order-insensitively now and shown sorted, so real
  additions/removals are easy to spot.
