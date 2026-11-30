-- Building one flip-flop out of another (the 5 steps in Notes.md).
library ieee;
use ieee.std_logic_1164.all;

-- D out of JK: from the K-maps, J = D and K = D'
entity d_from_jk is
  port (clk, d : in std_logic; q : buffer std_logic);
end entity;

architecture structure of d_from_jk is
  signal not_d : std_logic;
begin
  not_d <= not d;
  ff : entity work.jk_ff port map (clk => clk, j => d, k => not_d, q => q);
end architecture;

library ieee;
use ieee.std_logic_1164.all;

-- D out of SR: S = D and R = D'
entity d_from_sr is
  port (clk, d : in std_logic; q : buffer std_logic);
end entity;

architecture structure of d_from_sr is
  signal not_d : std_logic;
begin
  not_d <= not d;
  ff : entity work.sr_ff port map (clk => clk, s => d, r => not_d, q => q);
end architecture;

library ieee;
use ieee.std_logic_1164.all;

-- T out of SR: S = Q'T and R = QT (Q goes back into the inputs)
entity t_from_sr is
  port (clk, t : in std_logic; q : buffer std_logic);
end entity;

architecture structure of t_from_sr is
  signal s, r : std_logic;
begin
  s <= (not q) and t;
  r <= q and t;
  ff : entity work.sr_ff port map (clk => clk, s => s, r => r, q => q);
end architecture;
