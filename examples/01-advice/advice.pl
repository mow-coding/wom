# SPDX-License-Identifier: Apache-2.0
use strict;
use warnings;

my (%members, %missing, %seen, %outgoing, %incoming);
<STDIN>;  # TSV header
while (<STDIN>) {
    s/\r?\n$//;
    my ($member, $adviser) = split /\t/;
    die "Self-nomination\n" if $member eq $adviser;
    $members{$member} = 1;
    $missing{$member} = 1 if $adviser eq 'UNKNOWN';
    next if $adviser eq 'NONE' or $adviser eq 'UNKNOWN';
    next if $seen{$member}{$adviser}++;
    ++$outgoing{$member};
    ++$incoming{$adviser};
}

print "member\toutgoing\tincoming_observed\tincoming_upper\n";
for my $member (sort keys %members) {
    my $count = $missing{$member} ? 'UNKNOWN' : ($outgoing{$member} // 0);
    my $observed = $incoming{$member} // 0;
    my $upper = $observed + scalar(grep { $_ ne $member } keys %missing);
    print join("\t", $member, $count, $observed, $upper), "\n";
}
