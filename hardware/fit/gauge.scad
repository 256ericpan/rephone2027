// rePhone A0 • slip-fit outline gauge, units mm. No load-bearing features.
// Print flat. Check a bare, unpowered board or a dimensioned blank.
// Each end is open in the middle so connectors can extend past the board.
board = "XIAO";  // [XIAO,SHT40]
gap = 0.35;      // radial clearance PER SIDE
wall = 2.4;
height = 3.2;
opening = 13;
assert(board == "XIAO" || board == "SHT40");
nominal = board == "XIAO" ? [17.8,21] : [20,40];
w = nominal.x + gap*2;
l = nominal.y + gap*2;
assert(gap >= 0 && wall >= 1.6 && height > 0);
assert(opening > 0 && opening < nominal.x-3);
echo("inside",w,l,"outside",w+2*wall,l+2*wall);

// The 1.4 mm shelf leaves an open window under the component area.
// Each end stop starts above the continuous bottom flange.
flange = 1.4;
lip = 1.4;
assert(height > flange);
difference(){
    cube([w+2*wall,l+2*wall,height]);
    translate([wall,wall,flange]) cube([w,l,height+1]);
    translate([wall+lip,wall+lip,-1]) cube([w-2*lip,l-2*lip,height+2]);
    translate([wall+(w-opening)/2,-1,flange]) cube([opening,l+2*wall+2,height+1]);
}
