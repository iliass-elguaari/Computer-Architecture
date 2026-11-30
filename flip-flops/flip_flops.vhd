-- The basic flip-flops. All of them change on the rising edge of clk.
library ieee;
use ieee.std_logic_1164.all;

-- SR: S=1 sets, R=1 resets, both 0 holds. S=R=1 is not allowed.
entity sr_ff is
  port (clk, s, r : in std_logic; q : buffer std_logic := '0');
end entity;

architecture behavior of sr_ff is
begin
  process (clk)
  begin
    if rising_edge(clk) then
      if s = '1' and r = '1' then
        q <= 'X';
      elsif s = '1' then
        q <= '1';
      elsif r = '1' then
        q <= '0';
      end if;
    end if;
  end process;
end architecture;

library ieee;
use ieee.std_logic_1164.all;

-- JK: like SR but J=K=1 toggles instead of being invalid.
entity jk_ff is
  port (clk, j, k : in std_logic; q : buffer std_logic := '0');
end entity;

architecture behavior of jk_ff is
begin
  process (clk)
  begin
    if rising_edge(clk) then
      if j = '1' and k = '1' then
        q <= not q;
      elsif j = '1' then
        q <= '1';
      elsif k = '1' then
        q <= '0';
      end if;
    end if;
  end process;
end architecture;

library ieee;
use ieee.std_logic_1164.all;

-- D: Q+ = D
entity d_ff is
  port (clk, d : in std_logic; q : buffer std_logic := '0');
end entity;

architecture behavior of d_ff is
begin
  process (clk)
  begin
    if rising_edge(clk) then
      q <= d;
    end if;
  end process;
end architecture;

library ieee;
use ieee.std_logic_1164.all;

-- T: T=1 toggles, T=0 holds. Q+ = T xor Q
entity t_ff is
  port (clk, t : in std_logic; q : buffer std_logic := '0');
end entity;

architecture behavior of t_ff is
begin
  process (clk)
  begin
    if rising_edge(clk) then
      q <= t xor q;
    end if;
  end process;
end architecture;
