-- Walks every flip-flop through its characteristic table and checks Q+ each clock.
-- Any wrong value stops the simulation with an error.
library ieee;
use ieee.std_logic_1164.all;

entity tb_flip_flops is
end entity;

architecture test of tb_flip_flops is
  signal clk : std_logic := '0';
  signal s, r, j, k, d, t : std_logic := '0';
  signal q_sr, q_jk, q_d, q_t : std_logic;
  signal q_d_jk, q_d_sr, q_t_sr : std_logic;

  -- give the inputs (and any gates in front of the flip-flop) time to settle,
  -- then one clock pulse
  procedure tick(signal c : out std_logic) is
  begin
    wait for 2 ns;
    c <= '1'; wait for 4 ns;
    c <= '0'; wait for 4 ns;
  end procedure;
begin
  sr : entity work.sr_ff port map (clk, s, r, q_sr);
  jk : entity work.jk_ff port map (clk, j, k, q_jk);
  dd : entity work.d_ff port map (clk, d, q_d);
  tt : entity work.t_ff port map (clk, t, q_t);
  d_jk : entity work.d_from_jk port map (clk, d, q_d_jk);
  d_sr : entity work.d_from_sr port map (clk, d, q_d_sr);
  t_sr : entity work.t_from_sr port map (clk, t, q_t_sr);

  process
  begin
    -- SR: set, hold, reset, hold
    s <= '1'; r <= '0'; tick(clk); assert q_sr = '1' report "SR set failed" severity failure;
    s <= '0'; r <= '0'; tick(clk); assert q_sr = '1' report "SR hold after set failed" severity failure;
    s <= '0'; r <= '1'; tick(clk); assert q_sr = '0' report "SR reset failed" severity failure;
    s <= '0'; r <= '0'; tick(clk); assert q_sr = '0' report "SR hold after reset failed" severity failure;

    -- JK: set, toggle, toggle, reset, hold
    j <= '1'; k <= '0'; tick(clk); assert q_jk = '1' report "JK set failed" severity failure;
    j <= '1'; k <= '1'; tick(clk); assert q_jk = '0' report "JK toggle 1->0 failed" severity failure;
    tick(clk);                     assert q_jk = '1' report "JK toggle 0->1 failed" severity failure;
    j <= '0'; k <= '1'; tick(clk); assert q_jk = '0' report "JK reset failed" severity failure;
    j <= '0'; k <= '0'; tick(clk); assert q_jk = '0' report "JK hold failed" severity failure;

    -- D (plain, from JK, from SR): Q+ = D for every combination of Q and D
    for i in 0 to 3 loop
      if i = 1 or i = 2 then d <= '1'; else d <= '0'; end if;  -- 0,1,1,0 covers all Q/D pairs
      tick(clk);
      assert q_d = d report "D flip-flop failed" severity failure;
      assert q_d_jk = d report "D built from JK failed (J=D, K=D')" severity failure;
      assert q_d_sr = d report "D built from SR failed (S=D, R=D')" severity failure;
    end loop;

    -- T (plain and from SR): T=0 holds, T=1 toggles
    t <= '0'; tick(clk);
    assert q_t = '0' and q_t_sr = '0' report "T hold at 0 failed" severity failure;
    t <= '1'; tick(clk);
    assert q_t = '1' and q_t_sr = '1' report "T toggle 0->1 failed (S=Q'T, R=QT)" severity failure;
    tick(clk);
    assert q_t = '0' and q_t_sr = '0' report "T toggle 1->0 failed" severity failure;
    t <= '0'; tick(clk);
    assert q_t = '0' and q_t_sr = '0' report "T hold failed" severity failure;

    report "all flip-flop checks passed";
    wait;
  end process;
end architecture;
