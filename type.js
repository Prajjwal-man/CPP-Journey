const fns = [];
for (var i = 0; i < 3; i++) {
  fns.push(() => i * 2);
}
console.log(fns[0]() + fns[2]());