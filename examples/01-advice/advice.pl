# SPDX-License-Identifier: Apache-2.0
use strict;
use warnings;

my (%none, %members, %missing, %seen, %outgoing, %incoming);
my $header = <STDIN>;
die "Invalid header\n" unless defined($header) and $header =~ /\Amember\tadviser\r?\n\z/;
while (<STDIN>) {
    s/\r?\n$//;
    die "Invalid row\n" unless /\A[A-Za-z0-9_-]+\t[A-Za-z0-9_-]+\z/;
    my ($member, $adviser) = split /\t/;
    die "Reserved member ID\n" if $member =~ /\A(?:NONE|UNKNOWN)\z/i;
    $none{$member} = 1 if $adviser eq 'NONE';
    die "Self-nomination\n" if $member eq $adviser;
    $members{$member} = 1;
    $missing{$member} = 1 if $adviser eq 'UNKNOWN';
    next if $adviser eq 'NONE' or $adviser eq 'UNKNOWN';
    next if $seen{$member}{$adviser}++;
    ++$outgoing{$member};
    ++$incoming{$adviser};
}

die "Empty roster\n" unless keys %members;
for my $person (keys %incoming) {
    die "Outside roster\n" unless exists $members{$person};
}
for my $person (keys %members) {
    my $modes = ($none{$person} // 0) + ($missing{$person} // 0) + (exists $outgoing{$person} ? 1 : 0);
    die "Mixed response\n" if $modes != 1;
}

print "member\toutgoing\tincoming_observed\tincoming_upper\n";
for my $member (sort keys %members) {
    my $count = $missing{$member} ? 'UNKNOWN' : ($outgoing{$member} // 0);
    my $observed = $incoming{$member} // 0;
    my $upper = $observed + scalar(grep { $_ ne $member } keys %missing);
    print join("\t", $member, $count, $observed, $upper), "\n";
}
